# Miniature camera lens, 6 elements, 8.61 mm, f/2.06

- lens: US10310223B2/embodiment-5
- source: US10310223B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.61
- f_number: 2.06
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.61 mm at f/2.06, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.65 | air | stop |
| 2 | 3.614 | 1.45 | 1.544 / 55.9 | element 1, asphere |
| 3 | 24.67 | 0.55 | air | asphere |
| 4 | 28.397 | 0.556 | 1.544 / 55.9 | element 2, asphere |
| 5 | -6.761 | 0.16 | air | asphere |
| 6 | 5.469 | 0.686 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.878 | 1.54 | air | asphere |
| 8 | 2934.681 | 1.45 | 1.639 / 23.3 | element 4, asphere |
| 9 | -11.913 | 0.08 | air | asphere |
| 10 | 7.566 | 1.1 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.99 | 0.149 | air | asphere |
| 12 | 2.819 | 0.645 | 1.515 / 56.5 | element 6, asphere |
| 13 | 2.546 | 0.7 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.089909 | -6.6574E-04 | 2.7861E-04 | -5.2968E-05 | -1.0459E-06 | 1.4349E-06 | 0 | 0 |
| 3 | -90 | -6.6146E-03 | 4.0674E-03 | -1.5168E-03 | 3.2874E-04 | -2.513E-05 | 0 | 0 |
| 4 | 83.345 | -1.2073E-02 | 1.5078E-02 | -8.3139E-03 | 2.5784E-03 | -3.5902E-04 | 1.9496E-05 | 0 |
| 5 | -21.332 | 2.0724E-02 | -7.7281E-03 | 2.2333E-03 | -9.8359E-04 | 3.9053E-04 | -4.9258E-05 | 0 |
| 6 | -32.835 | 1.6149E-02 | -2.2924E-02 | 9.8462E-03 | -3.2476E-03 | 7.5414E-04 | -8.0613E-05 | 0 |
| 7 | -1.4393 | -3.1652E-02 | 6.6435E-03 | -2.3191E-03 | 6.7438E-04 | -8.2834E-05 | 0 | 0 |
| 8 | -90 | 6.4163E-03 | 1.6797E-03 | -5.2033E-04 | 3.2549E-05 | -1.5183E-06 | 0 | 0 |
| 9 | 6.2064 | -3.9081E-02 | 3.4729E-02 | -1.6216E-02 | 4.6003E-03 | -7.91E-04 | 7.3489E-05 | -2.8128E-06 |
| 10 | 8.3938 | -4.6801E-02 | 2.6586E-02 | -1.1113E-02 | 2.2242E-03 | -2.4974E-04 | 1.1779E-05 | 3.0136E-09 |
| 11 | -2.5313 | -3.2352E-02 | 1.4353E-02 | -2.2973E-03 | -2.8342E-04 | 1.3817E-04 | -1.7029E-05 | 7.2337E-07 |
| 12 | -5.0185 | -8.9009E-02 | 3.2895E-02 | -7.0218E-03 | 9.3381E-04 | -7.175E-05 | 2.9357E-06 | -6.2611E-08 |
| 13 | -6.3038 | -5.3854E-02 | 1.4282E-02 | -3.1678E-03 | 4.2863E-04 | -3.0498E-05 | 1.9385E-06 | -1.0842E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.61 | mm | 0.0344 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.6 | mm | 0.0608 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.1 | mm | 0.0808 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.58 | mm | 0.149 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -70.11 | mm | 0.561 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -259.23 | mm | 2.07 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
