# Telephoto lens, 5 elements, 13.79 mm, f/2.95

- lens: US12181730B2/embodiment-3
- source: US12181730B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.79
- f_number: 2.95
- half_field_deg: 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 13.79 mm at f/2.95, with a half field of 9.4 degrees.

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
- Half field: 9.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.615 | air | stop |
| 2 | 4.378 | 2.1 | 1.613 / 59 | element 1, asphere |
| 3 | -10.92 | 0.068 | air | asphere |
| 4 | 16.219 | 0.542 | 1.693 / 33.7 | element 2, asphere |
| 5 | 2.331 | 0.545 | air | asphere |
| 6 | 82.048 | 1.815 | 1.559 / 40.4 | element 3, asphere |
| 7 | -3.938 | 0.03 | air | asphere |
| 8 | 94.826 | 0.396 | 1.697 / 16.3 | element 4, asphere |
| 9 | -104.586 | -0.042 | air | asphere |
| 10 | infinity | 0.081 | air |  |
| 11 | 2.171 | 0.33 | 1.607 / 26.6 | element 5, asphere |
| 12 | 1.582 | 1.68 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 6.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2243 | -6.2017E-04 | -1.6305E-04 | 3.5995E-06 | -5.0286E-06 | 0 | 0 | 0 |
| 3 | 0 | 9.6393E-03 | -2.0127E-03 | 5.2113E-04 | -1.144E-04 | 9.0521E-06 | 0 | 0 |
| 4 | 9.2274 | -2.6718E-02 | 5.2581E-03 | 3.8679E-04 | -2.6609E-04 | 3.0922E-05 | -8.035E-07 | 0 |
| 5 | -0.2484 | -3.2785E-02 | 1.2957E-03 | 4.6515E-04 | 3.2216E-04 | -1.2195E-04 | 1.181E-05 | 0 |
| 6 | 0 | 3.5963E-02 | -1.2071E-02 | 1.7758E-03 | 3.2488E-04 | -9.9852E-05 | 7.3185E-06 | 0 |
| 7 | -1.4667 | 2.3939E-02 | -7.1268E-03 | 4.2197E-03 | -2.2809E-03 | 6.2455E-04 | -6.1859E-05 | 0 |
| 8 | -90 | -5.3559E-03 | -1.3356E-02 | 1.5078E-02 | -7.3687E-03 | 1.5262E-03 | -6.8346E-05 | -1.0377E-05 |
| 9 | -90 | -2.047E-02 | -6.7302E-03 | 1.4768E-02 | -8.5473E-03 | 2.1814E-03 | -2.2751E-04 | 4.9392E-06 |
| 11 | -0.0022269 | -1.2681E-01 | 2.6902E-02 | 2.019E-03 | -5.4101E-03 | 1.8754E-03 | -2.6115E-04 | 1.1135E-05 |
| 12 | -2.331 | -9.8525E-02 | 4.1788E-02 | -1.3088E-02 | 2.5116E-03 | -2.2978E-04 | 5.0503E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.79 | mm | 0.0552 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.78 | mm | 0.0542 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 71.39 | mm | 0.571 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.18 | mm | 0.0974 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
