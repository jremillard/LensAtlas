# Camera lens, 5 elements, 16.03 mm, f/3.4

- lens: US12287458B2/embodiment-6
- source: US12287458B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.03
- f_number: 3.4
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 16.03 mm at f/3.4, with a half field of 15.3 degrees.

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
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.077 | air | stop |
| 2 | 3.168 | 1.27 | 1.544 / 56 | element 1, asphere |
| 3 | 42.685 | 0.1 | air | asphere |
| 4 | 11.137 | 0.27 | 1.7 / 17 | element 2, asphere |
| 5 | 5.79 | 3.898 | air | asphere |
| 6 | -6.603 | 0.27 | 1.566 / 37.4 | element 3, asphere |
| 7 | 10.818 | 2.568 | air | asphere |
| 8 | -9.766 | 1.596 | 1.66 / 20.4 | element 4, asphere |
| 9 | -4.4 | 0.1 | air | asphere |
| 10 | -23.209 | 0.3 | 1.544 / 56 | element 5, asphere |
| 11 | 6.164 | 0.5 | air | asphere |
| 12 | infinity | 0.376 | 1.517 / 64.2 |  |
| 13 | infinity | 0.752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.057369 | 7.7086E-04 | -4.4735E-05 | 5.0564E-05 | -4.9671E-06 | -1.1864E-07 | 6.5183E-08 | 3.9134E-09 |
| 3 | 50 | 2.0917E-03 | 4.901E-04 | -7.8366E-05 | -6.7128E-06 | 1.712E-06 | 2.1031E-07 | -3.6036E-08 |
| 4 | 6.3429 | -1.1797E-03 | 2.8039E-03 | -9.8981E-04 | 3.6235E-04 | -9.3234E-05 | 1.3592E-05 | -8.0419E-07 |
| 5 | 1.5856 | -2.9861E-04 | 2.8656E-03 | -9.0211E-04 | 3.9944E-04 | -9.4536E-05 | 1.0837E-05 | -1.2824E-07 |
| 6 | 9.1068 | -1.7439E-02 | 8.974E-03 | -2.3699E-03 | -2.4592E-04 | 3.8573E-04 | -1.0805E-04 | 1.0458E-05 |
| 7 | 14.625 | -1.5286E-02 | 1.2108E-02 | -5.1524E-03 | 1.5156E-03 | -2.8781E-04 | 3.0376E-05 | -1.3632E-06 |
| 8 | 4.8132 | -9.5408E-03 | 2.8119E-03 | -5.5099E-04 | 7.4234E-05 | -6.0853E-06 | 2.7215E-07 | -4.9024E-09 |
| 9 | -2.8781 | -3.7433E-03 | -5.0012E-03 | 1.9517E-03 | -3.8445E-04 | 4.3506E-05 | -2.822E-06 | 9.7621E-08 |
| 10 | 22.001 | -2.9852E-02 | 1.8605E-05 | 8.0166E-04 | -1.6955E-04 | 1.962E-05 | -1.2775E-06 | 4.3432E-08 |
| 11 | -90 | -2.8015E-02 | 2.9924E-03 | -3.8796E-04 | 5.1328E-05 | -3.9058E-06 | 1.3397E-07 | -7.404E-10 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | -1.3901E-09 |
| 10 | -6.0165E-10 |
| 11 | -3.9102E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.03 | mm | 0.0641 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.22 | mm | 0.0498 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.6 | mm | 0.141 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.85 | mm | 0.0868 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.93 | mm | 0.0714 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
