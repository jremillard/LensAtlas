# Miniature camera lens, 4 elements, 1.87 mm, f/2.08

- lens: US11561370B2/embodiment-1
- source: US11561370B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.87
- f_number: 2.08
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens device". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.87 mm at f/2.08, with a half field of
43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.119302964 | air | stop |
| 2 | 0.85691905268 | 0.299598334 | 1.5445 / 55.99 | element 1, asphere |
| 3 | 2.6087552197 | 0.216895413 | air | asphere |
| 4 | -2.64844218448 | 0.170620228 | 1.6713 / 19.243 | element 2, asphere |
| 5 | -5.19223484586 | 0.142551788 | air | asphere |
| 6 | -1.04233335616 | 0.343394009 | 1.5445 / 55.99 | element 3, asphere |
| 7 | -0.489587475158 | 0.118626659 | air | asphere |
| 8 | 1.4657445079 | 0.246559456 | 1.5445 / 55.99 | element 4, asphere |
| 9 | 0.53082257153 | 0.543724446 | air | asphere |
| 10 | infinity | 0.145 | 1.518 / 64.2 |  |
| 11 | infinity | 0.211589564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.25049 | 8.02807E-01 | -5.03831E+00 | 6.64518E+01 | -5.10646E+02 | 1.946E+03 | -3.07488E+03 |
| 3 | -70.0785 | 4.59343E-01 | -9.16699E+00 | 8.08623E+01 | -5.63988E+02 | 1.85033E+03 | -2.4938E+03 |
| 4 | 24.3843 | -1.04588E+00 | -2.96786E+00 | 2.98288E+01 | -5.48405E+02 | 3.10531E+03 | -4.97416E+03 |
| 5 | 79.6255 | -3.35511E-01 | 1.92769E+00 | -2.99257E+01 | 9.08357E+01 | -1.30703E+01 | -1.78777E+01 |
| 6 | -14.9726 | -7.67883E-01 | 1.14618E+01 | -6.03729E+01 | 1.58704E+02 | -2.0099E+02 | 9.30516E+01 |
| 7 | -0.922405 | 1.62077E+00 | -5.65325E+00 | 2.31035E+01 | -4.16117E+01 | 3.27777E+01 | -9.50515E+00 |
| 8 | -2.15829 | -9.02569E-01 | 9.20148E-01 | -3.75127E-01 | 1.31091E-02 | 3.35168E-02 | -6.77385E-03 |
| 9 | -5.13648 | -5.31484E-01 | 6.37673E-01 | -5.95682E-01 | 3.55957E-01 | -1.20424E-01 | 1.74797E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.019 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 43.5 deg | 2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 1.81371). The
  patent means something else, or the number was misread.
- Focal length: the table gives 1.88 mm and the patent prints 1.87. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
