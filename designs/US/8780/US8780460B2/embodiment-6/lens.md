# Miniature camera lens, 5 elements, 1.95 mm, f/1.95

- lens: US8780460B2/embodiment-6
- source: US8780460B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 1.95
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 1.95 mm at f/1.95, with a half field of
38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.094 | air | stop |
| 2 | 1.143 | 0.349 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.985 | 0.107 | air | asphere |
| 4 | 1.302 | 0.18 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.264 | 0.172 | air | asphere |
| 6 | -2.341 | 0.458 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.541 | 0.07 | air | asphere |
| 8 | -0.428 | 0.19 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.532 | 0.035 | air | asphere |
| 10 | 1.422 | 0.324 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.56 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15289 | -7.1592E-02 | 3.5538E-01 | -4.8821E+00 | 1.8802E+01 | -3.9386E+01 | -1.4193E+00 | 0 |
| 3 | 1.6921 | -7.9344E-01 | -1.2455E-01 | -8.6323E-01 | -9.5748E-01 | -2.0423E+00 | -1.0239E+01 | 0 |
| 4 | 0.14007 | -1.1926E+00 | -1.804E+00 | -4.6316E+00 | 2.6554E+01 | -3.2784E+01 | -1.7379E+01 | 0 |
| 5 | -0.80069 | -4.2658E-01 | -2.3912E+00 | 2.6669E+00 | 1.3844E+01 | -4.6017E+01 | 3.137E+01 | 0 |
| 6 | 0.61053 | -1.3401E-01 | -4.7036E-01 | 4.9181E+00 | -9.1908E+00 | -2.6452E-01 | 3.826E+01 | -5.5416E+01 |
| 7 | -1.4588 | 3.2918E-01 | -7.0597E-01 | 2.4089E+00 | -6.2803E+00 | 5.7473E+00 | 9.5216E+00 | 0 |
| 8 | -2.6174 | 6.871E-01 | -3.6764E-01 | 3.1004E+00 | -1.9212E+01 | 3.9602E+01 | -3.4609E+01 | 6.9904E+00 |
| 9 | -3.7665 | 3.4752E-02 | 1.7886E+00 | -5.1394E+00 | 8.7862E+00 | -8.6126E+00 | 3.5353E+00 | -2.092E-01 |
| 10 | -0.27525 | -1.5286E+00 | 3.8842E+00 | -7.985E+00 | 1.0985E+01 | -8.9136E+00 | 3.8619E+00 | -6.9368E-01 |
| 11 | -5.597 | -5.668E-01 | 1.1672E+00 | -1.9252E+00 | 2.031E+00 | -1.3255E+00 | 4.8611E-01 | -7.5555E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 79.1 | mm | 0.633 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.84 | mm | 0.0947 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.96 | mm | 0.0157 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 79.75): very weak meniscus element, rounded radii and
  thickness (table 79.75, printed 79.10).
