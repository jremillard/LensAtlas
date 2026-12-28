# Infrared lens, 5 elements, 0.85 mm, f/1.8

- lens: US11762173B2/embodiment-3
- source: US11762173B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.85
- f_number: 1.8
- half_field_deg: 60.4
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5
elements and 10 aspheric surfaces. The focal length is 0.85 mm at f/1.8, with a half field of 60.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.992 | 0.768 | 1.526 / 61.5 | element 1, asphere |
| 2 | 2.574 | 0.602 | air | asphere |
| 3 | 0.941 | 0.22 | 1.641 / 19.5 | element 2, asphere |
| 4 | 1.079 | 0.215 | air | asphere |
| 5 | infinity | 0.053 | air | stop |
| 6 | 6.551 | 0.806 | 1.7 / 29.2 | element 3, asphere |
| 7 | -0.722 | 0.02 | air | asphere |
| 8 | 1.113 | 0.154 | 1.641 / 19.5 | element 4, asphere |
| 9 | 0.627 | 0.503 | air | asphere |
| 10 | 1.28 | 0.626 | 1.641 / 19.5 | element 5, asphere |
| 11 | 2.241 | 0.2 | air | asphere |
| 12 | infinity | 0.08 | 1.508 / 64.2 |  |
| 13 | infinity | 0.097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -26.581 | 8.3732E-02 | -2.8745E-02 | 6.5652E-03 | -8.6668E-04 | 4.9505E-05 | 0 | 0 |
| 2 | 2.5605 | 3.3347E-01 | -1.4129E-01 | -1.7666E-01 | 1.2223E-01 | -1.9431E-02 | 0 | 0 |
| 3 | -3.3423 | 5.0456E-01 | -1.722E+00 | 8.1107E+00 | -3.0272E+01 | 3.0184E+01 | 0 | 0 |
| 4 | -0.20526 | 3.8739E-01 | -4.1328E-01 | 1.3294E+01 | -5.9826E-01 | -2.1619E+01 | 0 | 0 |
| 6 | 42.275 | -6.4296E-02 | -3.4414E-01 | -2.8684E+00 | 1.3846E+01 | 0 | 0 | 0 |
| 7 | -0.68545 | 3.8158E-01 | -1.7917E+00 | 3.2222E+00 | -3.3615E+00 | 7.1968E-01 | 3.7988E+00 | 3.7471E-03 |
| 8 | -31.221 | -2.0304E-01 | -1.0408E+00 | 1.178E+00 | -1.8332E-01 | -3.2662E+00 | 0 | 0 |
| 9 | -8.0509 | -1.6909E-01 | -1.3128E-01 | -9.3849E-03 | 3.8215E-01 | -4.0394E-01 | 1.3762E-01 | 3.4611E-02 |
| 10 | -3.4596 | -7.2611E-02 | -1.2433E-01 | 3.8112E-01 | -4.0606E-01 | 2.0618E-01 | -4.8047E-02 | 0 |
| 11 | 0.27351 | 2.3167E-01 | -1.9086E+00 | 3.3987E+00 | -3.0023E+00 | 1.4291E+00 | -3.5013E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.85 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.02 | mm | 0.0162 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.07 | mm | 0.0566 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms,
  wavelength.
