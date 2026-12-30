# Immersion lithography system with 6 mirrors, 4:1, NA 1.2, fifth example

- lens: US9500943B2/table-7
- source: US9500943B2
- example: Fifth example, Tables 7 and 8, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 1.2
- wavelength_um: 0.193306
- reading: AI

## Description

A catadioptric projection system by Nikon for printing computer chips with light of 193 nm and a
liquid between lens and wafer, from the patent "Projection optical system, exposure apparatus, and
exposure method". 6 mirrors in the first part correct color and field curvature; the picture is a
field beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.306 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 45 from surface 1.
- Stop: surface 37.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: image heights up to 18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8 | 1.5603261 |  |
| 2 | sphere | infinity | 9.4878 | air |  |
| 3 | even asphere | -1694.255 | 25.3802 | 1.5603261 |  |
| 4 | sphere | -244.04741 | 1.9583 | air |  |
| 5 | sphere | 2654.01531 | 49.2092 | 1.5603261 |  |
| 6 | sphere | -159.85154 | 1.1545 | air |  |
| 7 | sphere | 294.54453 | 34.3095 | 1.5603261 |  |
| 8 | sphere | -572.08259 | 156.2051 | air |  |
| 9 | even asphere | -485.955875 | -136.2051 | mirror |  |
| 10 | even asphere | -1707.592 | 412.6346 | mirror |  |
| 11 | sphere | -418.20026 | -205.0204 | mirror |  |
| 12 | sphere | -604.0413 | 160.2153 | mirror |  |
| 13 | even asphere | -811.365609 | -211.6245 | mirror |  |
| 14 | sphere | 320.60531 | 226.6245 | mirror |  |
| 15 | sphere | 224.1326 | 25.2194 | 1.5603261 |  |
| 16 | sphere | 346.75878 | 1 | air |  |
| 17 | sphere | 215.47954 | 34.36 | 1.5603261 |  |
| 18 | even asphere | 4953.192 | 1 | air |  |
| 19 | sphere | 266.87857 | 19.9995 | 1.5603261 |  |
| 20 | sphere | 329.19442 | 1 | air |  |
| 21 | sphere | 196.4324 | 20 | 1.5603261 |  |
| 22 | sphere | 115.8741 | 6.4756 | air |  |
| 23 | even asphere | 170.000085 | 39.3045 | 1.5603261 |  |
| 24 | sphere | 99.87482 | 55.9109 | air |  |
| 25 | sphere | -412.64757 | 24.7282 | 1.5603261 |  |
| 26 | even asphere | 150.544595 | 94.8545 | air |  |
| 27 | even asphere | infinity | 57.3966 | 1.5603261 |  |
| 28 | sphere | -227.16104 | 1 | air |  |
| 29 | sphere | 504.83819 | 20 | 1.5603261 |  |
| 30 | sphere | 407.86902 | 12.3535 | air |  |
| 31 | sphere | 595.98854 | 43.0398 | 1.5603261 |  |
| 32 | sphere | -2001.40538 | 1 | air |  |
| 33 | sphere | 711.19871 | 32.6046 | 1.5603261 |  |
| 34 | sphere | 8598.79354 | 32.0466 | air |  |
| 35 | sphere | 36209.93141 | 30 | 1.5603261 |  |
| 36 | sphere | -1731.78793 | 1 | air |  |
| 37 | sphere | infinity | 12.6069 | air | aperture stop |
| 38 | sphere | 503.84491 | 53.3626 | 1.5603261 |  |
| 39 | sphere | -1088.61181 | 1 | air |  |
| 40 | sphere | 192.53858 | 61.7603 | 1.5603261 |  |
| 41 | sphere | 521.19424 | 1 | air |  |
| 42 | sphere | 122.792 | 59.8433 | 1.5603261 |  |
| 43 | even asphere | 289.246397 | 1 | air |  |
| 44 | sphere | 79.97315 | 39.6326 | 1.5014548 |  |
| 45 | even asphere | 96.330297 | 1 | air |  |
| 46 | sphere | 84.68828 | 36.1715 | 1.5014548 |  |
| 47 | sphere | infinity | 1 | 1.43664 | water |
| 48 | sphere | infinity |  |  | image |

Materials are given by index: 1.5603261 is fused silica, 1.5014548 calcium fluoride, the last one
the liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.87641E-08 | -1.70437E-11 | 2.46285E-15 | -2.74317E-19 | 2.07062E-23 | -7.7953E-28 |
| 9 | 0 | 2.50612E-09 | 2.9524E-14 | 4.37607E-18 | -5.55238E-22 | 3.88749E-26 | -1.13016E-30 |
| 10 | 0 | -6.92554E-09 | 1.39659E-13 | -1.09871E-18 | 3.37519E-23 | -1.45573E-27 | 2.27951E-32 |
| 13 | 0 | 1.93713E-09 | 1.07185E-12 | -3.34552E-16 | 3.54315E-20 | -5.95219E-24 | 3.41899E-28 |
| 18 | 0 | 1.37544E-07 | -1.06394E-11 | 7.70843E-17 | 4.90298E-20 | -3.23126E-24 | 6.76814E-29 |
| 23 | 0 | 2.41559E-07 | -1.03766E-11 | -6.75114E-17 | 1.11214E-19 | -9.45408E-24 | 3.57981E-28 |
| 26 | 0 | 2.6215E-08 | -9.2548E-12 | -1.77845E-16 | 5.60675E-20 | -2.81549E-24 | 6.8945E-30 |
| 27 | 0 | -1.2643E-08 | 1.64939E-13 | -6.24373E-18 | 2.07576E-22 | -5.071E-27 | 1.49848E-31 |
| 43 | 0 | 5.92282E-08 | -1.5664E-12 | 1.38582E-16 | -4.07966E-21 | 1.49819E-25 | 1.10869E-30 |
| 45 | 0 | 2.42802E-07 | 4.29662E-11 | 1.6223E-15 | 6.50272E-19 | 3.23667E-22 | -9.21777E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 1 | mm | 0.0115 | printed | Table 7 |
| magnification | lateral magnification |  | -0.25 |  | 0.00026 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: surface 14 is printed without a mark and is a mirror; surface 29 is marked as
  a mirror and is the front of a glass lens; the space behind surface 32 is marked as water and is
  gas; the term with r^12 of surface 3 is printed 2.07022e-23 and taken as 2.07062e-23. Without
  these corrections the light of the exposed field does not come together; each of them was found by
  setting the printed numbers free one after the other.
- **Doubtful values:** `bf` is printed 1, calculated 1.0105 for rays near the axis. The lens is
  corrected only for a ring away from the axis, and there both follow.
- Traced in space at the full numerical aperture, points of the wafer 14 and 18 mm from the axis are
  sharp to 0.021 and 0.086 waves rms after focusing, and their heights follow within 0.04 µm.
- On the axis the mirrors stand in the way; the axis is used only to check the table.
- Surfaces called ASP in the patent are printed with their curvature; the radii here are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.25), and the patent gives
  the numerical aperture where the picture is.
