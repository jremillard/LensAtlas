# Miniature camera lens, 4 elements, 7.31 mm, f/2.7

- lens: US9753254B2/embodiment-1
- source: US9753254B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.31
- f_number: 2.7
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 7.31 mm at f/2.7, with a half field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.983 | 1.16 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.856 | 0.142 | air | asphere |
| 3 | infinity | 0.301 | air | stop |
| 4 | -2.041 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | -44.883 | 1.954 | air | asphere |
| 6 | 12.682 | 0.718 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.948 | 0.149 | air | asphere |
| 8 | -18.211 | 0.268 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.241 | 0.4 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 1.155 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.5824 | 2.3141E-02 | 6.106E-04 | 9.114E-04 | -4.2555E-04 | 1.2551E-04 | 0 |
| 2 | 30.202 | 2.0975E-02 | 5.1272E-03 | -6.5661E-03 | 3.5066E-03 | -5.4245E-04 | 0 |
| 4 | 0.03599 | 3.4051E-01 | -3.4149E-01 | 2.8462E-01 | -1.5E-01 | 3.6297E-02 | 0 |
| 5 | 90 | 3.1787E-01 | -2.723E-01 | 2.0605E-01 | -8.4993E-02 | 8.2219E-03 | 7.2199E-03 |
| 6 | 52.196 | 7.3545E-03 | -2.4244E-02 | 1.0277E-02 | -6.8006E-03 | 1.0792E-03 | 7.0772E-05 |
| 7 | -80.734 | -1.9451E-02 | -5.9541E-03 | -5.4648E-03 | 2.9856E-03 | -6.253E-04 | 5.1479E-05 |
| 8 | 90 | -1.0289E-01 | 3.5013E-02 | 3.9644E-03 | -2.6975E-03 | 2.7538E-04 | 6.5242E-06 |
| 9 | -31.724 | -6.7294E-02 | 3.2905E-02 | -8.9993E-04 | -1.7794E-03 | 2.6735E-04 | 1.1511E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.31 | mm | 0.0292 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.66 | mm | 0.0453 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.03 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
