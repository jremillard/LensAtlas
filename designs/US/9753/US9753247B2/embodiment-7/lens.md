# Miniature camera lens, 4 elements, 4.09 mm, f/2.9

- lens: US9753247B2/embodiment-7
- source: US9753247B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.9
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.09 mm at f/2.9, with a half field of 28.3 degrees.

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
- Half field: 28.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64 | 0.444 | 1.535 / 55.7 | element 1, asphere |
| 2 | -21.982 | -0.02 | air | asphere |
| 3 | infinity | 0.076 | air | stop |
| 4 | 13.042 | 0.78 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.871 | 0.849 | air | asphere |
| 6 | 3.635 | 0.477 | 1.535 / 55.7 | element 3, asphere |
| 7 | 8.495 | 0.361 | air | asphere |
| 8 | -46.893 | 0.9 | 1.535 / 55.7 | element 4, asphere |
| 9 | 2.23 | 0.25 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.7712 | 1.3423E-01 | -1.1374E-01 | -6.4369E-02 | -1.1032E-01 | 2.384E-01 | 2.3631E-01 | -3.4262E-01 |
| 2 | -1 | -2.4544E-01 | 3.2891E-01 | -2.4909E-01 | 1.424E-01 | 1.2284E-01 | 9.7207E-02 | -4.9082E-01 |
| 4 | -1 | -1.7918E-01 | 3.1464E-01 | -5.5037E-02 | 2.2967E-01 | -5.05E-01 | 1.5255E-01 | 2.2602E-01 |
| 5 | 1.1741 | -1.3802E-02 | 1.03E-01 | -8.251E-02 | 1.0863E-01 | -3.9451E-02 | 2.6958E-01 | -3.3504E-01 |
| 6 | 4.725 | -6.1748E-02 | -7.5192E-02 | 8.5919E-02 | -5.8381E-02 | 0 | 0 | 0 |
| 7 | -3.0232 | -1.0119E-01 | 2.3181E-02 | -3.7884E-02 | 2.2245E-02 | -9.8787E-03 | 3.7003E-04 | 0 |
| 8 | -20 | -3.105E-01 | 2.77E-01 | -2.8468E-01 | 1.3938E-01 | -2.0445E-02 | -1.7637E-03 | 0 |
| 9 | -0.41408 | -2.5754E-01 | 1.8884E-01 | -1.0357E-01 | 3.007E-02 | -4.2931E-03 | 2.3726E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.48 | mm | 0.0918 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
