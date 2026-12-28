# Miniature camera lens, 6 elements, 5.99 mm, f/1.78

- lens: US10520704B2/embodiment-1
- source: US10520704B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 1.78
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.99 mm at f/1.78, with a half field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.969 | 1.2 | 1.545 / 56 | element 1, asphere |
| 2 | 2.274 | 2.886 | air | asphere |
| 3 | -2.541 | 1.202 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.896 | 0.1 | air | asphere |
| 5 | 4.851 | 1.105 | 1.544 / 55.9 | element 3, asphere |
| 6 | 25.641 | 0.933 | air | asphere |
| 7 | infinity | 1.534 | air | stop |
| 8 | 10.609 | 2.5 | 1.534 / 55.9 | element 4, asphere |
| 9 | -14.055 | 0.1 | air | asphere |
| 10 | 6.297 | 2.421 | 1.534 / 55.9 | element 5, asphere |
| 11 | -3.95 | 0.18 | air | asphere |
| 12 | -2.398 | 0.838 | 1.639 / 23.5 | element 6, asphere |
| 13 | -10.191 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 2.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.8364 | 2.9927E-03 | -7.0072E-04 | 4.3597E-05 | -6.0258E-07 |
| 2 | -0.50899 | -5.8766E-03 | -9.9775E-04 | -1.5542E-06 | 1.7477E-06 |
| 3 | -3.9115 | -3.6236E-03 | -4.5836E-04 | -1.0819E-05 | 3.8876E-06 |
| 4 | -3.0389 | 2.9924E-03 | -7.179E-04 | 9.5032E-05 | -3.9643E-06 |
| 5 | -2.6795 | -8.2108E-03 | 1.1468E-03 | -7.7113E-05 | 5.0157E-06 |
| 6 | -99 | -7.5672E-03 | 7.5914E-04 | -6.5812E-05 | 6.0498E-06 |
| 8 | 4.8854 | 1.5738E-03 | -4.3482E-04 | 5.3516E-05 | -2.5631E-06 |
| 9 | -29.736 | -4.1239E-03 | 5.2208E-04 | 1.9173E-05 | -2.9121E-06 |
| 10 | -4.9884 | -3.791E-03 | 1.7805E-04 | 8.7013E-05 | -8.208E-06 |
| 11 | -10.562 | -1.1773E-02 | 1.2706E-03 | -6.059E-05 | 3.9511E-07 |
| 12 | -5.188 | 7.2514E-04 | -7.652E-04 | 8.8278E-05 | -1.6677E-06 |
| 13 | -87.433 | 1.5103E-02 | -2.5644E-03 | 2.3532E-04 | -6.8159E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.02 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.47 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.8 | mm | 0.0864 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.74 | mm | 0.0939 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.12 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
