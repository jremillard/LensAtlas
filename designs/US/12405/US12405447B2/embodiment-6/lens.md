# Wide-angle lens, 8 elements, 2.3 mm, f/2.09

- lens: US12405447B2/embodiment-6
- source: US12405447B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 2.09
- half_field_deg: 85.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length
is 2.3 mm at f/2.09, with a half field of 85.1 degrees.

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
- Half field: 85.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8668 | 0.8 | 1.734 / 51.5 | element 1 |
| 2 | 3.0643 | 3.13 | air |  |
| 3 | -3.5445 | 0.848 | 1.544 / 56 | element 2, asphere |
| 4 | -7.2863 | 2.393 | air | asphere |
| 5 | infinity | 0.058 | air | stop |
| 6 | 12.0077 | 0.996 | 1.667 / 48.3 | element 3 |
| 7 | -7.4624 | 0.289 | air |  |
| 8 | 16.9052 | 1.026 | 1.534 / 56 | element 4, asphere |
| 9 | -6.9328 | 0.09 | air | asphere |
| 10 | infinity | 0.01 | air |  |
| 11 | 5.7285 | 1.756 | 1.734 / 51.5 | element 5 |
| 12 | -6.0912 | 0.005 | 1.55 / 43.9 | element 6 |
| 13 | -6.0912 | 0.6 | 1.946 / 17.9 | element 7 |
| 14 | 8.0603 | 0.332 | air |  |
| 15 | 7.5717 | 0.36 | 1.686 / 18.4 | element 8, asphere |
| 16 | 9.3098 | 1.5 | air | asphere |
| 17 | infinity | 0.7 | 1.516 / 64.1 |  |
| 18 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.210285 | 2.23057104E-02 | -1.3376919E-03 | -2.40355876E-04 | 8.9685884E-05 | -1.33132343E-05 | 9.65291957E-07 | -2.78815178E-08 |
| 4 | -19.15145 | 2.21585544E-02 | 1.44967705E-03 | -4.56105844E-04 | 2.59091923E-05 | 5.63203564E-05 | -1.47048387E-05 | 1.24884935E-06 |
| 8 | -90 | 4.80581698E-03 | 1.00619875E-03 | -1.31774319E-03 | 1.09957179E-03 | -5.42490394E-04 | 1.55200735E-04 | -2.36958169E-05 |
| 9 | 8.302074 | 3.95241212E-03 | 6.76211766E-04 | 3.12024125E-04 | -2.15531727E-04 | 9.89131464E-05 | -2.57014122E-05 | 3.6954175E-06 |
| 15 | -3.256312 | -1.23206956E-02 | 1.27874773E-03 | -1.54740862E-03 | 1.32103714E-03 | -8.84802508E-04 | 3.91767227E-04 | -1.07243757E-04 |
| 16 | -2.496643 | -2.8327614E-03 | -1.28892124E-03 | 2.24319707E-03 | -1.79946956E-03 | 8.66760085E-04 | -2.56811732E-04 | 4.51266939E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 8 | 1.47854241E-06 | 0 |
| 9 | -2.13939542E-07 | 0 |
| 15 | 1.61699274E-05 | -1.02968134E-06 |
| 16 | -4.2951385E-06 | 1.68872161E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.79 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.05 | mm | 0.0564 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.34 | mm | 0.0747 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.29 | mm | 0.0343 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 54.52 | mm | 0.436 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
