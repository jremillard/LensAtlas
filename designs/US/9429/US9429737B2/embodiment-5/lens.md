# Miniature camera lens, 6 elements, 3.72 mm, f/2.08

- lens: US9429737B2/embodiment-5
- source: US9429737B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 2.08
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.72 mm at f/2.08, with a half field
of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.216 | air | stop |
| 2 | 1.713 | 0.399 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.883 | 0.159 | air | asphere |
| 4 | 1.873 | 0.315 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.228 | 0.285 | air | asphere |
| 6 | -650.737 | 0.442 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.164 | 0.189 | air | asphere |
| 8 | -0.884 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.632 | 0.06 | air | asphere |
| 10 | 1.324 | 0.257 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.163 | 0.684 | air | asphere |
| 12 | 2.218 | 0.441 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.316 | 0.492 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80127 | 1.6215E-04 | 2.4657E-02 | -5.9368E-02 | 6.8896E-02 | -5.1579E-02 | 0 | 0 |
| 3 | -18.942 | -3.5149E-02 | -1.729E-02 | 2.4805E-02 | -6.0852E-02 | 1.0929E-02 | 0 | 0 |
| 4 | -3.7087 | -1.2811E-01 | -6.203E-04 | -9.2327E-03 | -2.184E-03 | -2.3253E-02 | 0 | 0 |
| 5 | -3.624 | -8.3352E-02 | -1.0709E-01 | 6.9476E-02 | -7.552E-02 | -2.9837E-02 | 2.8753E-02 | 0 |
| 6 | -50 | -7.7997E-02 | -1.2557E-01 | 5.5161E-02 | -8.4086E-02 | -1.2756E-02 | 4.7667E-02 | 0 |
| 7 | -15.819 | -1.105E-01 | -6.863E-02 | -8.544E-02 | 1.0959E-01 | -4.4328E-02 | 1.5147E-02 | 0 |
| 8 | -3.61 | -3.9188E-02 | -3.6457E-01 | 6.8104E-01 | -6.2465E-01 | 3.0367E-01 | -5.6361E-02 | 0 |
| 9 | -1.0349 | -4.5563E-02 | -7.7785E-02 | 2.8647E-01 | -2.5086E-01 | 9.674E-02 | -7.9207E-03 | 0 |
| 10 | -7.4356 | 7.8825E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | -0.21293 | 1.7556E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -16.318 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.6552 | -1.8221E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.92 | mm | 0.0554 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.48 | mm | 0.132 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.84 | mm | 0.0467 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.99 | mm | 0.0319 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.19 | mm | 0.0575 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
