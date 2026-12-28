# Miniature camera lens, 7 elements, 5.9 mm, f/2

- lens: US10444471B2/embodiment-9
- source: US10444471B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.9
- f_number: 2
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.9 mm at f/2, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.797 | air | stop |
| 2 | 1.693 | 1.144 | 1.518 / 63.5 | element 1, asphere |
| 3 | -7.597 | 0.208 | air | asphere |
| 4 | -47.255 | 0.16 | 1.614 / 26 | element 2, asphere |
| 5 | 2.869 | 0.395 | air | asphere |
| 6 | -16.484 | 0.335 | 1.582 / 30.2 | element 3, asphere |
| 7 | -194.932 | 0.305 | air | asphere |
| 8 | -7.04 | 0.16 | 1.639 / 23.5 | element 4, asphere |
| 9 | -7.991 | 0.076 | air | asphere |
| 10 | 52.892 | 0.267 | 1.669 / 19.5 | element 5, asphere |
| 11 | -30.341 | 1.198 | air | asphere |
| 12 | infinity | 0.231 | 1.511 / 56.8 | element 6, asphere |
| 13 | 2.584 | 0.209 | air | asphere |
| 14 | -203.252 | 0.418 | 1.669 / 19.5 | element 7, asphere |
| 15 | -18.029 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20655 | 9.0627E-04 | 4.1231E-03 | -3.8051E-03 | 2.299E-03 | -4.637E-04 | 0 | 0 |
| 3 | -51.216 | 6.0717E-03 | 2.8119E-02 | -3.2431E-02 | 1.8361E-02 | -5.7022E-03 | 7.6152E-04 | 0 |
| 4 | 90 | -1.2975E-01 | 3.7254E-01 | -4.1725E-01 | 2.5679E-01 | -8.5998E-02 | 1.242E-02 | 0 |
| 5 | -11.923 | -1.0451E-01 | 3.8708E-01 | -3.3534E-01 | 1.7516E-01 | -3.1904E-02 | 0 | 0 |
| 6 | 78.783 | -2.5761E-02 | 1.294E-01 | -3.9405E-03 | -3.548E-02 | 1.8943E-02 | 2.4793E-04 | 0 |
| 7 | -90 | -2.6961E-02 | 3.171E-02 | 4.5403E-02 | -7.9923E-02 | 3.4569E-02 | -1.968E-03 | 0 |
| 8 | 22.947 | -2.8298E-02 | -2.946E-01 | 5.3811E-01 | -6.9435E-01 | 4.8062E-01 | -1.3178E-01 | 0 |
| 9 | -15.029 | 3.9245E-02 | -1.4466E-01 | 3.5274E-01 | -4.5334E-01 | 2.9114E-01 | -7.0313E-02 | 0 |
| 10 | 90 | -4.816E-02 | 1.2037E-01 | -4.2596E-02 | -3.3463E-02 | 2.9253E-02 | -5.8908E-03 | 0 |
| 11 | 8.8132 | -7.2722E-02 | 6.7858E-02 | -4.3196E-02 | 4.9167E-02 | -3.134E-02 | 7.5795E-03 | 0 |
| 12 | -36.735 | -1.458E-01 | -6.1088E-02 | 1.6256E-01 | -1.1708E-01 | 4.0165E-02 | -6.4712E-03 | 3.8825E-04 |
| 13 | -2.3425 | -1.601E-01 | 4.0189E-02 | 1.6555E-02 | -2.1999E-02 | 9.0453E-03 | -1.7797E-03 | 1.4181E-04 |
| 14 | -90 | -1.6022E-01 | 2.1321E-01 | -1.7035E-01 | 7.1405E-02 | -1.5484E-02 | 1.5851E-03 | -5.4648E-05 |
| 15 | -43.069 | -2.1992E-01 | 2.2302E-01 | -1.2488E-01 | 3.3137E-02 | -2.6981E-03 | -3.623E-04 | 5.654E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.94 | mm | 0.248 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -99.1 | mm | 0.793 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 28.86 | mm | 0.231 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 29.55 | mm | 0.236 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
