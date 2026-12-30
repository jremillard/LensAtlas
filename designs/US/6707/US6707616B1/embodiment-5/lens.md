# Lens with mirror for 157 nm wafer scanners, NA 0.6, embodiment 5

- lens: US6707616B1/embodiment-5
- source: US6707616B1
- example: Embodiment 5, Table 5, in text.md
- type: lithography lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A projection lens by Nikon that copies the mask onto the wafer four times smaller, with the light of
a fluorine laser. The light passes five lenses and a concave mirror, and four of the lenses again. A
flat mirror turns the light to one more lens, a second flat mirror to the last three. All lenses are
of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 157 nm, the only one of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 83.47242 from surface 1.
- Stop: surface 26.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -231.87193 | 20 | 1.56 | A1 |
| 2 | sphere | -244.79824 | 50 | air |  |
| 3 | sphere | -513.7247 | 30 | 1.56 | A2 |
| 4 | sphere | -258.44409 | 326.710153 | air |  |
| 5 | sphere | 1231.09312 | 20 | 1.56 | A3 |
| 6 | even asphere | 360.37184 | 153.952382 | air |  |
| 7 | sphere | 247.93778 | 70 | 1.56 | A4 |
| 8 | even asphere | -3176.57963 | 258.163716 | air |  |
| 9 | sphere | -160.72124 | 20 | 1.56 | A5 |
| 10 | even asphere | 47747.21102 | 142.114876 | air |  |
| 11 | sphere | -465.25991 | -142.114876 | mirror | mirror M0 |
| 12 | even asphere | 47747.21102 | -20 | 1.56 | A5 |
| 13 | sphere | -160.72124 | -258.163716 | air |  |
| 14 | even asphere | -3176.57963 | -70 | 1.56 | A4 |
| 15 | sphere | 247.93778 | -153.952382 | air |  |
| 16 | even asphere | 360.37184 | -20 | 1.56 | A3 |
| 17 | sphere | 1231.09312 | -326.710153 | air |  |
| 18 | sphere | -258.44409 | -30 | 1.56 | A2 |
| 19 | sphere | -513.7247 | -7 | air |  |
| 20 | sphere | infinity | 175 | mirror | mirror M1 |
| 21 | even asphere | -4661.49096 | 30 | 1.56 | B1 |
| 22 | sphere | -698.03846 | 447.687777 | air |  |
| 23 | sphere | infinity | -498.922351 | mirror | mirror M2 |
| 24 | even asphere | -411.542 | -70 | 1.56 | B2 |
| 25 | sphere | 816.05499 | -3 | air |  |
| 26 | sphere | infinity | -5 | air | stop |
| 27 | sphere | -221.06022 | -60 | 1.56 | B3 |
| 28 | even asphere | -586.68226 | -173.02851 | air |  |
| 29 | even asphere | -141.10262 | -104.3868 | 1.56 | B4 |
| 30 | sphere | 772.99694 | -14.234034 | air |  |
| 31 | sphere | infinity |  |  | image |

All lenses are of calcium fluoride. The number is the index at 157 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.77914E-09 | 2.6764E-13 | 7.49968E-18 | 1.70456E-22 |
| 6 | 0 | -1.61751E-09 | -4.21807E-14 | 3.55946E-19 | 6.65954E-24 |
| 8 | 0 | 2.06937E-09 | 3.95989E-14 | -8.56301E-20 | -2.86013E-24 |
| 10 | 0 | -1.99929E-09 | 3.48648E-14 | 3.35332E-19 | 2.86698E-23 |
| 12 | 0 | -1.99929E-09 | 3.48648E-14 | 3.35332E-19 | 2.86698E-23 |
| 14 | 0 | 2.06937E-09 | 3.95989E-14 | -8.56301E-20 | -2.86013E-24 |
| 16 | 0 | -1.61751E-09 | -4.21807E-14 | 3.55946E-19 | 6.65954E-24 |
| 21 | 0 | -1.26585E-08 | -1.59095E-13 | -1.32303E-18 | -2.13107E-23 |
| 24 | 0 | 3.87097E-09 | 1.24414E-14 | 7.95736E-20 | -9.48948E-25 |
| 28 | 0 | -3.20229E-09 | 1.80878E-14 | -9.25279E-21 | -8.00264E-24 |
| 29 | 0 | 3.20579E-08 | 2.6532E-12 | 1.83993E-16 | 7.51169E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0001 | printed | table |
| image | image distance from the last surface |  | -14.234034 | mm | 0.005 | printed | table, distance to the wafer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent office mixes up 3 and 8 in many numbers and has lost minus signs of
  exponents (10^13 instead of 10^-13). Lens group and mirror are passed twice, so many numbers are
  printed twice and show which one is right. The minus signs of the exponents were put back.
- Surface 28: the radius is printed as 586.68226. It is -586.68226: with it image distance
  (-14.23403) and magnification (0.2500000) fit exactly and the path difference is 0.003 waves.
- Surface 4: thickness 826.710153, on the way back 326.710153; the second fits. Surface 23:
  thickness printed without its minus sign.
- Surface 6: radius 360.37184 and 360.87184; surface 8: -3176.57963 and -8176.57963; surface 10:
  47747.21102 and 47747.20963. The first ones fit.
- A strip of the field away from the axis is used.
- The flat mirrors stand at 45 degrees in the real lens. They are written here as mirrors square to
  the axis, as in the table.
- Path difference with these numbers: 0.0027 waves rms on the axis, 0.0028 at 7.92 mm and 0.0065 at
  13.2 mm image height.
- The table was read by an AI from the text of the patent and traced before it was taken.
