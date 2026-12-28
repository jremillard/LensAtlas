# Miniature camera lens, 5 elements, 5.84 mm, f/2.6

- lens: US9864165B2/embodiment-8
- source: US9864165B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.84
- f_number: 2.6
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.84 mm at f/2.6, with a half field of 20.5 degrees.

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
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.55 | air | stop |
| 2 | 1.37 | 0.781 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.581 | 0.2 | air | asphere |
| 4 | 10.873 | 0.319 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.602 | 0.418 | air | asphere |
| 6 | 4.269 | 0.314 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.96 | 0.364 | air | asphere |
| 8 | -4.437 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | -12.124 | 0.428 | air | asphere |
| 10 | -2.761 | 1.175 | 1.65 / 21.4 | element 5, asphere |
| 11 | -5.835 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.2453 | 1.4504E-01 | -5.6702E-02 | 7.6761E-02 | -7.3778E-02 | 4.0345E-02 | -7.7431E-03 |
| 3 | 15.831 | -1.1263E-01 | 2.6673E-01 | -4.2309E-01 | 4.2589E-01 | -2.2889E-01 | 4.9554E-02 |
| 4 | 83.153 | -1.5594E-01 | 5.1947E-01 | -8.4859E-01 | 9.4746E-01 | -6.038E-01 | 1.5535E-01 |
| 5 | 6.8904 | -7.4508E-02 | 3.2424E-01 | -2.6407E-01 | 2.3224E-01 | -1.4157E-01 | 9.0573E-02 |
| 6 | -62.459 | -2.7858E-02 | 1.2896E-02 | 1.6036E-01 | -1.1333E-01 | 2.0061E-02 | 0 |
| 7 | -81.234 | -1.0284E-01 | 5.5645E-02 | 8.7241E-02 | 1.6876E-02 | -3.0286E-02 | 0 |
| 8 | -36.451 | -1.0147E-01 | -1.6754E-01 | 2.6888E-01 | -3.9705E-02 | -6.7363E-02 | 2.4832E-02 |
| 9 | 89.797 | 2.7167E-02 | -1.2287E-01 | 1.9895E-01 | -1.2223E-01 | 3.2143E-02 | -3.2177E-03 |
| 10 | 2.5949 | -6.5458E-02 | 2.9803E-02 | -1.3041E-02 | 9.5289E-03 | -3.6212E-03 | 5.5104E-04 |
| 11 | 1.4648 | -8.0871E-02 | 2.7861E-02 | -1.1087E-02 | 3.0001E-03 | -4.9739E-04 | 3.1937E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.84 | mm | 0.0234 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.49 | mm | 0.156 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.04 | mm | 0.104 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.49 | mm | 0.0759 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
