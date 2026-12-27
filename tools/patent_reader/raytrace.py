"""A small paraxial and real ray tracer, independent of Optiland, to test each reading."""

# ruff: noqa: E501, E741

import math

import numpy as np

np.seterr(all="ignore")


class Lens:
    def __init__(s, R, D, n, k, A, stop, obj=math.inf):
        s.c = [0.0 if math.isinf(r) or r == 0 else 1 / r for r in R]
        s.t = D
        s.n = n
        s.k = k
        s.A = A
        s.stop = stop
        s.obj = obj
        s.N = len(R)
        s.c2 = [c + 2 * a.get(2, 0) for c, a in zip(s.c, A)]

    def parax(s, y, u, a=0, b=None, n0=None):
        n0 = (1.0 if a == 0 else s.n[a - 1]) if n0 is None else n0
        b = s.N if b is None else b
        for i in range(a, b):
            n1 = s.n[i]
            u = (n0 * u - y * (n1 - n0) * s.c2[i]) / n1
            n0 = n1
            if i < b - 1:
                y = y + s.t[i] * u
        return y, u

    def efl(s, a=0, b=None):
        b = s.N if b is None else b
        y, u = s.parax(1.0, 0.0, a, b, 1.0)
        return -1 / (u * s.n[b - 1]) if u else math.inf

    def bfl(s):
        y, u = s.parax(1.0, 0.0)
        return -y / u if u else math.inf

    def efl_air(s, a, b):
        """surfaces a..b-1 taken out and put in air"""
        n0 = 1.0
        y, u = 1.0, 0.0
        for i in range(a, b):
            n1 = s.n[i] if i < b - 1 else 1.0
            u = (n0 * u - y * (n1 - n0) * s.c2[i]) / n1
            n0 = n1
            if i < b - 1:
                y += s.t[i] * u
        return -1 / u if u else math.inf

    def epos(s):
        """paraxial entrance pupil position from surface 0 and its magnification"""
        y, u = 0.0, 1.0
        st = s.stop
        if st == 0:
            return 0.0, 1.0
        # reverse trace from stop centre
        n1 = s.n[st - 1]
        for i in range(st - 1, -1, -1):
            y = y - s.t[i] * u
            n0 = 1.0 if i == 0 else s.n[i - 1]
            u = (n1 * u + y * (n1 - n0) * s.c2[i]) / n0
            n1 = n0
        ep = -y / u
        # height mag: ray at stop height1 parallel
        return ep, None

    def sag(s, i, r2):
        c, k = s.c[i], s.k[i]
        q = np.sqrt(1 - (1 + k) * c * c * r2)
        z = c * r2 / (1 + q)
        d = c / q  # dz/dr / r
        r = np.sqrt(r2)
        for p, a in s.A[i].items():
            if a:
                z = z + a * r**p
                d = d + a * p * r ** (p - 2) if p >= 2 else d
        return z, d

    def first(s, i, X, Y, Z, L, M, N, T):
        """Newton can land on a later crossing of a steep asphere: look for an earlier one on the way there"""
        T0 = -Z / N
        r = np.sqrt((X + T0 * L) ** 2 + (Y + T0 * M) ** 2)
        bad = ~np.isfinite(T)
        lo = np.where(bad, T0, np.minimum(T0, T)) - 0.4 * r
        hi = np.where(bad, T0 + 0.8 * r, T)
        n = 20

        def F(t):
            x = X + t * L
            y = Y + t * M
            return Z + t * N - s.sag(i, x * x + y * y)[0]

        w = np.linspace(0, 1, n + 1)[:, None]
        t = lo + (hi - lo) * w
        q = F(t[:-1]) if True else 0
        q = np.vstack([q, np.where(bad, F(hi), np.nan)[None]])
        sg = (q[:-1] < 0) & (q[1:] > 0)
        j = np.argmax(sg, axis=0)
        has = sg.any(axis=0)
        if not has.any():
            return T
        k = np.arange(len(T))
        a = t[j, k]
        b = t[np.minimum(j + 1, n), k]
        for _ in range(36):
            m = (a + b) / 2
            f = F(m)
            g = f > 0
            b = np.where(g, m, b)
            a = np.where(g, a, m)
        return np.where(has, (a + b) / 2, T)

    def trace(s, X, Y, Z, L, M, N, last=None):
        """from plane at surface 0 vertex coordinates (Z relative to surface 0)"""
        n0 = 1.0
        last = s.N if last is None else last
        H = []
        for i in range(last):
            T = -Z / N
            if s.c[i] != 0 or s.A[i]:
                x = X + T * L
                y = Y + T * M
                # conic: closed form; asphere: Newton from there
                c_, q_ = s.c[i], 1 + s.k[i] * N * N
                B = N - c_ * (x * L + y * M)
                r0 = x * x + y * y
                g_ = B * B - c_ * c_ * r0 * q_
                dt = c_ * r0 / (B + np.sqrt(g_))
                T1 = T + dt
                if s.A[i]:
                    for it in range(14):
                        x = X + T * L
                        y = Y + T * M
                        z = Z + T * N
                        sg, d = s.sag(i, x * x + y * y)
                        dt = (sg - z) / (N - d * (x * L + y * M))
                        T = T + dt
                        e = np.abs(dt)
                        if not (e > 1e-10).any():
                            break
                else:
                    T = T1
                if s.A[i] and getattr(s, "safe", False):
                    T = s.first(i, X, Y, Z, L, M, N, T)
                X, Y, Z = X + T * L, Y + T * M, Z + T * N
                sg, d = s.sag(i, X * X + Y * Y)
                bad = np.abs(Z - sg) > 1e-6
                X = np.where(bad, np.nan, X)
                nx, ny, nz = -d * X, -d * Y, 1.0
                m = np.sqrt(nx * nx + ny * ny + 1)
                nx, ny, nz = nx / m, ny / m, nz / m
            else:
                X, Y, Z = X + T * L, Y + T * M, Z * 0.0
                nx = ny = 0.0 * X
                nz = 1.0 + 0.0 * X
            H.append((X, Y))
            n1 = s.n[i]
            if n1 != n0:
                mu = n0 / n1
                ci = L * nx + M * ny + N * nz
                g = np.sqrt(1 - mu * mu * (1 - ci * ci)) - mu * ci
                L, M, N = mu * L + g * nx, mu * M + g * ny, mu * N + g * nz
            n0 = n1
            Z = Z - (s.t[i] if i < s.N - 1 or last < s.N else 0.0)
        return X, Y, Z, L, M, N, H

    def field(s, ang, epd, n=6, obj_h=None, dz=None):
        """fan of rays for an object angle; returns image x,y at the image plane given by t[-1] and the chief ray"""
        a = math.radians(ang)
        ep, _ = s.epos()
        M0, N0 = math.sin(a), math.cos(a)

        def start(px, py):  # px,py in pupil plane at ep, perpendicular offsets
            Y = py - ep * math.tan(a) if abs(ep) < 1e6 else py
            X = px
            return X, Y

        def atstop(px, py):
            X, Y = start(px, py)
            o = np.ones_like(X)
            r = s.trace(X, Y, 0 * o, 0 * o, M0 * o, N0 * o, s.stop + 1)
            return r[6][-1]

        # aim chief: scan then newton
        g = np.linspace(-3, 3, 241) * epd
        xs, ys = atstop(0 * g, g)
        ok = ~np.isnan(ys)
        if not ok.any():
            return None
        idx = np.where(ok[:-1] & ok[1:] & (ys[:-1] * ys[1:] <= 0))[0]
        if len(idx) == 0:
            j = np.nanargmin(np.abs(ys))
            c = g[j]
        else:
            j = idx[np.argmin(np.abs(g[idx]))]
            c = (
                g[j] - ys[j] * (g[j + 1] - g[j]) / (ys[j + 1] - ys[j])
                if ys[j + 1] != ys[j]
                else g[j]
            )
        for _ in range(8):
            h = 1e-4 * epd
            y0 = atstop(np.array([0.0, 0.0]), np.array([c, c + h]))[1]
            dd = (y0[1] - y0[0]) / h
            if not dd or np.isnan(dd):
                break
            c2 = c - y0[0] / dd
            if np.isnan(c2) or abs(c2 - c) > epd:
                break
            c = c2
        # stop radius from axis marginal ray
        X, Y = np.array([0.0]), np.array([epd / 2])
        r = s.trace(X, Y, 0 * X, 0 * X, 0 * X, 1 + 0 * X, s.stop + 1)
        rs = abs(r[6][-1][1][0])
        px = np.zeros(1)
        py = np.zeros(1)
        R = [(0.0, 0.0)] + [
            (i / n * math.cos(q), i / n * math.sin(q))
            for i in range(1, n + 1)
            for q in np.linspace(0, 2 * math.pi, 6 * i, endpoint=False)
        ]
        R = np.array(R) * rs
        tx, ty = R[:, 0], R[:, 1]
        px = tx * (epd / 2 / rs)
        py = c + ty * (epd / 2 / rs) * N0**0
        for _ in range(12):
            x, y = atstop(px, py)
            h = 1e-4 * epd
            xa, ya = atstop(px + h, py)
            xb, yb = atstop(px, py + h)
            a11, a21, a12, a22 = (xa - x) / h, (ya - y) / h, (xb - x) / h, (yb - y) / h
            D = a11 * a22 - a12 * a21
            ex, ey = tx - x, ty - y
            dx = (a22 * ex - a12 * ey) / D
            dy = (a11 * ey - a21 * ex) / D
            lim = epd * 0.3
            px = px + np.clip(np.nan_to_num(dx), -lim, lim)
            py = py + np.clip(np.nan_to_num(dy), -lim, lim)
        X, Y = start(px, py)
        o = np.ones_like(X)
        x, y, z, L, M, N, H = s.trace(X, Y, 0 * o, 0 * o, M0 * o, N0 * o)
        T = (s.t[-1] - z) / N
        return x + T * L, y + T * M, L / N, M / N
