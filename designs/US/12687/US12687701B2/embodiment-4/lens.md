# Wide-angle lens, 7 elements, 5.326 mm, f/1.65

- lens: US12687701B2/embodiment-4
- source: US12687701B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.326
- f_number: 1.65
- half_field_deg: 55.87
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 6 aspheric surfaces. The focal length is 5.326 mm at f/1.65, with a half field of
55.87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.187 behind surface 5, as printed in the patent. The patent counts it from the front of
  the first lens: 7.457 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -7.457 | air | printed place of the stop |
| 2 | -22.268 | 0.608 | 1.7738 / 47.17 | 1 in the patent, element 1, asphere |
| 3 | 9.873 | 2.293 | air | 2 in the patent, asphere |
| 4 | -8.701 | 4.743 | 1.497 / 81.59 | 3 in the patent, element 2 |
| 5 | -7.87 | 0.113 | air | 4 in the patent |
| 6 | 10.088 | 1.236 | 1.6131 / 60.61 | 5 in the patent, element 3 |
| 7 | -19.402 | 3.861 | air | 6 in the patent |
| 8 | 9.613 | 2.188 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -7 | 0 | air | 8 in the patent |
| 10 | -7 | 0.359 | 1.7283 / 28.31 | 9 in the patent, element 5 |
| 11 | 19 | 0.766 | air | 10 in the patent |
| 12 | 12.925 | 3.8 | 1.5831 / 59.46 | 11 in the patent, element 6, asphere |
| 13 | -3.718 | 0.077 | air | 12 in the patent, asphere |
| 14 | 1.935 | 0.349 | 1.8514 / 40.07 | 13 in the patent, element 7, asphere |
| 15 | 1.342 | 2.214 | air | 14 in the patent, asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 0.44 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -271.92 | 6.926E-03 | -1.0232E-03 | 9.1912E-05 | -5.5738E-06 | 2.0963E-07 | -4.1211E-09 | 2.839E-11 |
| 3 | -0.64343 | 1.0645E-02 | -9.3412E-04 | -3.0629E-05 | 2.2082E-05 | -2.9537E-06 | 1.8306E-07 | -4.463E-09 |
| 12 | 5.2736 | 8.0103E-04 | -3.1745E-05 | 6.1228E-06 | -3.8238E-07 | 4.6893E-09 | 2.9269E-10 | -8.8562E-12 |
| 13 | -17.724 | -2.5498E-04 | 2.3686E-04 | -3.1754E-06 | 2.1222E-07 | -1.3147E-08 | 7.144E-11 | 2.2249E-12 |
| 14 | -3.2658 | -8.6377E-03 | 7.0067E-04 | -3.6621E-05 | 1.6002E-06 | -5.0348E-08 | 6.764E-10 | -4.8045E-13 |
| 15 | -2.806 | -7.0854E-03 | 5.7252E-04 | -3.2595E-05 | 1.4011E-06 | -3.8503E-08 | 2.9401E-10 | 4.8272E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.326 | mm | 0.0213 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.734 | mm | 0.0699 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 57.115 | mm | 0.457 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.968 | mm | 0.0877 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.505 | mm | 0.068 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.939 | mm | 0.0555 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.391 | mm | 0.0431 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.016 | mm | 0.0561 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.87 deg | 5.39 | mm | 0.108 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Corrected on 2026-12-30: the stop is -0.187 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 7.457 leads there. At half to two thirds of the field the
  light spot is now 3.6 micrometers (rms radius); before, the light did not get through.
