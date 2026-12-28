# Miniature camera lens, 6 elements, 5.42 mm, f/2

- lens: US9557532B2/embodiment-6
- source: US9557532B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.42
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.42 mm at f/2, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.474 | air | stop |
| 2 | 2.022 | 0.598 | 1.566 / 71.2 | element 1, asphere |
| 3 | 4.904 | 0.141 | air | asphere |
| 4 | 2.648 | 0.26 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.149 | 0.433 | air | asphere |
| 6 | 7.184 | 0.441 | 1.535 / 55.7 | element 3, asphere |
| 7 | 4.851 | 0.239 | air | asphere |
| 8 | 4.486 | 0.338 | 1.535 / 55.7 | element 4, asphere |
| 9 | 31.716 | 0.531 | air | asphere |
| 10 | -2.105 | 0.5 | 1.64 / 23.3 | element 5, asphere |
| 11 | -2.417 | 0.219 | air | asphere |
| 12 | 1.647 | 0.6 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.318 | 0.945 | air | asphere |
| 14 | infinity | 0.284 | 1.517 / 64.2 |  |
| 15 | infinity | 0.755 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19454 | -4.0201E-03 | 6.69E-03 | -1.7924E-03 | -4.6755E-03 | 3.2793E-03 | -7.9282E-04 | 0 |
| 3 | -34.365 | -4.0799E-02 | 3.004E-02 | -1.2383E-02 | -6.2176E-04 | 2.0248E-03 | -4.4647E-04 | 0 |
| 4 | -18.018 | -3.8771E-02 | 1.7196E-02 | 8.7396E-03 | -7.2057E-03 | 2.4097E-03 | -1.6102E-04 | 0 |
| 5 | -7.3684 | -4.1195E-04 | 1.5929E-02 | 1.6057E-02 | -1.3652E-02 | 5.2244E-03 | -4.9035E-04 | 0 |
| 6 | -90 | -2.6124E-02 | 8.9167E-03 | -2.3954E-03 | 2.9599E-04 | 3.4786E-04 | 0 | 0 |
| 7 | -55.666 | -4.7494E-02 | -3.0196E-03 | 1.8307E-03 | -3.6699E-03 | 5.2309E-04 | 0 | 0 |
| 8 | -36.915 | -5.1583E-02 | -1.0515E-02 | -3.6353E-03 | -3.3355E-03 | 1.0393E-03 | 1.4469E-03 | -7.7574E-04 |
| 9 | -90 | -3.5092E-02 | -1.3584E-02 | 2.6359E-03 | 2.2706E-03 | -1.9039E-04 | -6.1503E-05 | 0 |
| 10 | -16.191 | -3.9013E-02 | -1.2535E-02 | 1.1399E-02 | -2.7566E-03 | 2.8199E-04 | 6.5687E-05 | -5.1286E-05 |
| 11 | -0.23127 | 2.9613E-02 | -1.4666E-02 | 3.4141E-03 | 8.3556E-04 | -1.2978E-04 | -7.5953E-05 | 1.2138E-05 |
| 12 | -8.3127 | -8.1337E-02 | 2.0604E-02 | -7.9195E-03 | 2.6E-03 | -4.519E-04 | 3.8352E-05 | -1.2725E-06 |
| 13 | -5.3148 | -4.853E-02 | 9.1282E-03 | -1.8756E-03 | 2.9931E-04 | -3.2573E-05 | 2.0058E-06 | -5.1547E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.42 | mm | 0.0217 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.65 | mm | 0.0452 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.39 | mm | 0.179 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.9 | mm | 0.239 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.72 | mm | 0.0778 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -67.52 | mm | 0.54 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -33.86 | mm | 0.271 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
