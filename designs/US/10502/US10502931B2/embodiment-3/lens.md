# Miniature camera lens, 7 elements, 4.11 mm, f/2.2

- lens: US10502931B2/embodiment-3
- source: US10502931B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.2
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.11 mm at f/2.2, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.306 | 0.382 | 1.584 / 28.2 | element 1, asphere |
| 2 | -2.675 | 0.05 | air | asphere |
| 3 | 1.474 | 0.302 | 1.559 / 40.4 | element 2, asphere |
| 4 | 1.56 | 0.334 | air | asphere |
| 5 | infinity | 0.088 | air | stop |
| 6 | 2.462 | 0.549 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.345 | 0.096 | air | asphere |
| 8 | 21.827 | 0.394 | 1.671 / 19.5 | element 4, asphere |
| 9 | 2.861 | 0.433 | air | asphere |
| 10 | -10.651 | 0.2 | 1.66 / 20.3 | element 5, asphere |
| 11 | -11.949 | 0.055 | air | asphere |
| 12 | -5.124 | 0.461 | 1.544 / 55.9 | element 6, asphere |
| 13 | -6.352 | 0.419 | air | asphere |
| 14 | 1.775 | 1.071 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.648 | 0.5 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.154 | -2.5338E-03 | -2.2152E-03 | -2.5777E-04 | 2.1883E-04 | 0 | 0 | 0 |
| 2 | -14.087 | -1.5086E-03 | -3.3055E-03 | -8.3981E-05 | 3.4737E-04 | 4.8596E-08 | 3.7426E-13 | 0 |
| 3 | -1.9532 | -5.8923E-02 | 9.4095E-03 | -1.7515E-02 | 1.1095E-02 | 0 | 0 | 0 |
| 4 | -1.6667 | -9.3111E-02 | -1.837E-02 | 3.4194E-03 | 1.0318E-02 | 2.7972E-12 | 0 | 0 |
| 6 | -2.4426 | 3.3758E-02 | -6.6234E-02 | -1.5445E-02 | 1.2373E-02 | -3.3411E-12 | 0 | 0 |
| 7 | -90 | 4.6243E-02 | -2.2309E-01 | 1.8628E-01 | -6.0035E-02 | 0 | 0 | 0 |
| 8 | -89.999 | 1.1116E-01 | -3.8574E-01 | 4.6494E-01 | -2.3077E-01 | 4.0717E-02 | 0 | 0 |
| 9 | 3.6727 | -3.3658E-02 | -9.2459E-02 | 1.2196E-01 | -6.1628E-02 | 7.3231E-03 | 2.4187E-07 | 0 |
| 10 | 61.854 | 9.8319E-06 | -2.7022E-01 | 4.222E-01 | -2.439E-01 | 5.7684E-02 | -4.1366E-03 | 0 |
| 11 | 16.641 | -9.5487E-03 | -2.1737E-01 | 3.0016E-01 | -1.7177E-01 | 5.7387E-02 | -1.0076E-02 | 0 |
| 12 | 7.507 | -6.2799E-02 | 3.1826E-01 | -3.5999E-01 | 2.1046E-01 | -5.9915E-02 | 6.4471E-03 | 0 |
| 13 | -5.5071 | -2.8455E-01 | 5.0723E-01 | -3.6545E-01 | 1.4257E-01 | -2.7912E-02 | 2.0391E-03 | 0 |
| 14 | -1.4947 | -3.0622E-01 | 2.4011E-01 | -1.3176E-01 | 4.7645E-02 | -1.068E-02 | 1.3335E-03 | -7.054E-05 |
| 15 | -4.3548 | -9.2463E-02 | 4.5838E-02 | -1.5897E-02 | 3.4738E-03 | -4.6574E-04 | 3.4909E-05 | -1.1397E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -46.1 | mm | 0.369 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.15 | mm | 0.169 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -158.25 | mm | 1.27 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -56.14 | mm | 0.449 | printed | TABLE-US-00008 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 22.2 | mm | 0.178 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
