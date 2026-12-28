# Miniature camera lens, 7 elements, 5.25 mm, f/2.3

- lens: USRE46710E/embodiment-8
- source: USRE46710E
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.25
- f_number: 2.3
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.25 mm at f/2.3, with a half field
of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 2.60231 | 0.26 | 1.64 / 23.3 | element 1, asphere |
| 3 | 2.00668 | 0.106 | air | asphere |
| 4 | 2.2015 | 0.99 | 1.535 / 56.3 | element 2, asphere |
| 5 | -11.1463 | 0.346 | air | asphere |
| 6 | -4.7228 | 0.321 | 1.64 / 23.3 | element 3, asphere |
| 7 | -48.5491 | 0.414 | air | asphere |
| 8 | 4.9338 | 0.484 | 1.544 / 55.9 | element 4, asphere |
| 9 | 29.6736 | 0.446 | air | asphere |
| 10 | -1.9698 | 0.325 | 1.64 / 23.3 | element 5, asphere |
| 11 | -2.31571 | 0.05 | air | asphere |
| 12 | 20.0141 | 0.602 | 1.535 / 56.3 | element 6, asphere |
| 13 | -2.15416 | 0.28 | air | asphere |
| 14 | -10.6763 | 0.815 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.65762 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.87197 | 5.76444E-03 | 6.77836E-03 | -5.79508E-03 | 6.3462E-04 | 2.80938E-04 | 0 |
| 3 | -7.05125 | 6.82854E-03 | 7.44529E-03 | -7.97931E-03 | 2.88554E-03 | -3.6543E-04 | 0 |
| 4 | -4.21527 | -1.88124E-02 | 3.15585E-02 | -2.97162E-02 | 1.07777E-02 | 4.04056E-04 | -1.51237E-03 |
| 5 | -1 | -3.45663E-02 | -8.80378E-03 | 8.07313E-03 | -1.03488E-02 | 5.76922E-03 | -1.38569E-03 |
| 6 | -15.0316 | -8.58122E-02 | 4.5472E-02 | -2.90295E-02 | 1.67409E-02 | -5.10758E-03 | 7.12025E-04 |
| 7 | -20 | -6.16598E-02 | 3.37248E-02 | -1.34429E-02 | 4.19445E-03 | -9.36374E-04 | 1.36346E-04 |
| 8 | -1 | -3.80057E-02 | -1.18302E-02 | 2.8834E-03 | -9.37494E-04 | -3.00913E-04 | 1.17673E-04 |
| 9 | -20 | -1.07876E-03 | -2.20889E-02 | 3.73994E-03 | 6.00516E-05 | -1.46197E-06 | -1.99974E-05 |
| 10 | -1.68151 | 1.08364E-01 | -8.35851E-02 | 4.22824E-02 | -1.5397E-02 | 3.52483E-03 | -3.71131E-04 |
| 11 | -3.54191 | 3.49958E-02 | -2.8355E-02 | 1.24576E-02 | -3.97761E-03 | 7.97191E-04 | -6.506E-05 |
| 12 | -1 | -3.35904E-02 | 1.34242E-02 | -3.19153E-03 | 3.46155E-04 | -7.73141E-07 | -2.53248E-06 |
| 13 | -8.3818 | -7.29355E-03 | -3.61728E-05 | 3.98074E-03 | -1.30863E-03 | 1.64216E-04 | -7.50878E-06 |
| 14 | -10 | -2.91808E-02 | 2.57097E-03 | 2.85784E-05 | 3.07096E-05 | 4.61581E-07 | -4.8754E-07 |
| 15 | -3.97864 | -1.83533E-02 | 2.64594E-03 | -3.47795E-04 | 2.8319E-05 | -1.4272E-06 | 3.16084E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.25 | mm | 0.021 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.52 | mm | 0.132 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.2 | mm | 0.0656 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.8 | mm | 0.0864 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.54 | mm | 0.26 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
