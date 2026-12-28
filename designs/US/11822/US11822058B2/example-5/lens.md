# Wide-angle lens, 6 elements, 1.46 mm, f/2.44

- lens: US11822058B2/example-5
- source: US11822058B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.44
- half_field_deg: 79.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.46 mm at f/2.44, with a half field of 79.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.2094 | 0.2647 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.8479 | 0.4834 | air | asphere |
| 3 | 5.6089 | 0.2915 | 1.671 / 19.24 | element 2, asphere |
| 4 | 9.279 | 0.0469 | air | asphere |
| 5 | infinity | -0.0206 | air | stop |
| 6 | 6.454 | 0.3563 | 1.535 / 55.69 | element 3, asphere |
| 7 | -1.2793 | 0.02 | air | asphere |
| 8 | 1.5913 | 0.5481 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.5308 | 0.1486 | air | asphere |
| 10 | -1.3089 | 0.2972 | 1.661 / 20.37 | element 5, asphere |
| 11 | -72.5927 | 0.2279 | air | asphere |
| 12 | 1.8134 | 0.6218 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.8634 | 0.2 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.25087E-02 | -7.122783E-02 | 5.005995E-02 | -1.29957E-02 | -5.339317E-03 | 3.718185E-03 | -4.647935E-04 |
| 2 | 0 | 7.651629E-02 | 1.595511E+00 | -6.680129E+00 | 1.155166E+01 | 1.92304E+01 | -5.888235E+01 | -6.434718E+00 |
| 3 | 0 | -6.612928E-01 | -1.62722E+00 | 5.070337E+00 | -1.358769E+01 | -1.169272E+01 | 9.236754E+01 | -4.671374E+01 |
| 4 | 0 | -5.352598E-01 | 1.042522E-01 | -3.659246E-01 | 8.19784E+00 | -5.305959E+01 | 1.262471E+02 | -7.856955E+01 |
| 6 | 0 | 2.878082E-01 | 1.090486E+00 | -6.343059E-01 | -2.595325E+00 | 8.389142E+00 | -2.87451E+00 | -1.467555E+01 |
| 7 | 0 | 2.386193E-01 | -1.300518E-02 | 2.915734E+00 | -2.299288E+00 | 8.146113E-01 | -5.492294E-01 | 1.060435E+01 |
| 8 | 0 | -3.580386E-02 | 7.586707E-01 | -7.995917E+00 | 4.647463E+01 | -1.384336E+02 | 2.064766E+02 | -1.26E+02 |
| 9 | 0 | -3.43599E-03 | -4.293507E-01 | 2.468508E+00 | -9.1877E-01 | -9.827602E+00 | 2.164491E+01 | -1.518947E+01 |
| 10 | 0 | 2.726412E-01 | 4.105693E-01 | -8.167526E+00 | 4.117646E+01 | -1.041626E+02 | 1.267483E+02 | -5.759182E+01 |
| 11 | 0 | 3.206008E-01 | 3.953662E-01 | -2.026529E+00 | 5.108369E+00 | -9.065113E+00 | 8.939331E+00 | -3.511051E+00 |
| 12 | 0 | -4.907161E-01 | 9.052728E-01 | -1.804219E+00 | 2.562662E+00 | -2.190852E+00 | 9.862871E-01 | -1.807467E-01 |
| 13 | 0 | -3.546533E-01 | 3.220927E-01 | -3.191399E-01 | 1.924989E-01 | -5.735314E-02 | 2.857176E-03 | 1.27346E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 79.9 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
