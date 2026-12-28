# Infrared lens, 5 elements, 5.45 mm, f/1.35

- lens: US9488807B2/embodiment-4
- source: US9488807B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 1.35
- half_field_deg: 30.1
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.45 mm at f/1.35, with a half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.06 | air | stop |
| 2 | 2.444 | 1.513 | 1.537 / 55.9 | element 1, asphere |
| 3 | 4.45 | 0.237 | air | asphere |
| 4 | 2.049 | 0.33 | 1.62 / 23.5 | element 2, asphere |
| 5 | 2.197 | 0.895 | air | asphere |
| 6 | -10.805 | 1.117 | 1.527 / 55.7 | element 3, asphere |
| 7 | -14.448 | 0.096 | air | asphere |
| 8 | 4.455 | 0.886 | 1.527 / 55.7 | element 4, asphere |
| 9 | -2.956 | 0.302 | air | asphere |
| 10 | -2.447 | 0.5 | 1.527 / 55.7 | element 5, asphere |
| 11 | 3.839 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 |  |
| 13 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4826 | 2.1799E-02 | -4.3923E-03 | 4.3601E-03 | -2.4011E-03 | 7.713E-04 | -1.2874E-04 | 8.9518E-06 |
| 3 | 4.341 | -5.3373E-02 | 2.7763E-02 | -2.1596E-02 | 1.3397E-02 | -5.2894E-03 | 1.1264E-03 | -1.0049E-04 |
| 4 | -3.8793 | -1.4105E-02 | -2.0189E-02 | 1.185E-02 | -4.8899E-03 | 2.2588E-03 | -6.7002E-04 | 7.9298E-05 |
| 5 | -7.8125 | 6.4727E-02 | -7.921E-02 | 5.5246E-02 | -2.853E-02 | 1.1602E-02 | -2.9846E-03 | 3.472E-04 |
| 6 | 44.93 | -2.1914E-02 | 9.0652E-03 | -1.374E-02 | 8.0386E-03 | -2.5292E-03 | 2.5915E-04 | 2.5836E-05 |
| 7 | 42.367 | -1.0322E-01 | 3.3571E-02 | -5.2703E-03 | -2.6707E-03 | 1.7615E-03 | -4.1129E-04 | 3.7411E-05 |
| 8 | 0.92265 | -7.8138E-02 | 3.8382E-02 | -2.4231E-02 | 1.102E-02 | -3.527E-03 | 6.0585E-04 | -3.9919E-05 |
| 9 | -0.79389 | 8.5059E-02 | -5.3686E-02 | 2.5398E-02 | -8.2308E-03 | 1.5459E-03 | -1.504E-04 | 5.9147E-06 |
| 10 | -11.493 | -7.17E-02 | 2.0679E-02 | -4.3508E-04 | -5.8019E-04 | 1.0295E-04 | -7.6917E-06 | 2.3599E-07 |
| 11 | 0.50656 | -7.6871E-02 | 2.7449E-02 | -8.0769E-03 | 1.5812E-03 | -1.909E-04 | 1.2663E-05 | -3.5629E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8 | mm | 0.064 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.44 | mm | 0.212 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -90.9 | mm | 0.727 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
