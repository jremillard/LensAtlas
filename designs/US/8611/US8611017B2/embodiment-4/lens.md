# Zoom lens, 6 elements, 4.701 to 13.399 mm, f/3.38 to 5.17

- lens: US8611017B2/embodiment-4
- source: US8611017B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.701 to 13.399
- f_number: 3.38 to 5.17
- half_field_deg: 34.72 to 12.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and image pickup device having
the same". It has 6 elements and 10 aspheric surfaces. The focal length is 4.701 to 13.399 mm at
f/3.38 to 5.17, with a half field of 34.72 to 12.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7011 | 3.3823 | 34.72 | 5.85008 | 1.26083 | 1.89171 | 0.30013 |
| 2 | 7.8996 | 3.7805 | 20.99 | 3.45351 | 2.8908 | 0.94414 | 2.01345 |
| 3 | 13.3988 | 5.168 | 12.68 | 0.39989 | 3.77807 | 0.61473 | 4.50995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.9672 | 0.64 | 1.54454 / 55.9 | element 1, asphere |
| 2 | 12.4773 | 0.3865 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 18.4967 | d3 | air | asphere |
| 4 | 2.7778 | 1.3154 | 1.54454 / 55.9 | element 3, asphere |
| 5 | -23310 | 0.2 | air | asphere |
| 6 | infinity | 0.25 | air | stop |
| 7 | 16.3389 | 0.9726 | 1.6298 / 19.2 | element 4, asphere |
| 8 | 4.7537 | d8 | air | asphere |
| 9 | -212100 | 1.6834 | 1.54454 / 55.9 | element 5, asphere |
| 10 | -2.9018 | d10 | air | asphere |
| 11 | -2.7194 | 0.45 | 1.53071 / 55.67 | element 6, asphere |
| 12 | -1111.9523 | d12 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.3995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.0351 | 3.718E-03 | -2.4145E-04 | 7.3163E-06 | 0 |
| 2 | 0.4494 | 9.5068E-03 | -1.3013E-03 | 6.5587E-05 | 0 |
| 3 | 26.6308 | 3.5642E-03 | -4.596E-04 | 1.5817E-05 | 0 |
| 4 | -0.1182 | 2.6554E-03 | 6.3836E-04 | 2.2038E-06 | 4.595E-05 |
| 5 | -1157000000 | 1.0894E-02 | -9.981E-04 | 0 | 0 |
| 7 | 52.7438 | -2.8654E-03 | -5.6948E-03 | 1.574E-03 | -6.6403E-04 |
| 8 | 0.3832 | -2.9564E-03 | -2.8904E-03 | 5.5043E-04 | 0 |
| 9 | -2421000000 | -7.8144E-03 | -1.5147E-03 | 1.0785E-04 | 0 |
| 10 | -3.3051 | -1.0433E-02 | 7.3724E-04 | 1.2763E-05 | 0 |
| 11 | -0.0125 | 1.7258E-02 | 9.4367E-04 | 5.8476E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7011 | mm | 0.0188 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.9634 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.72 deg, position 1 | 2.9 | mm | 0.058 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.8996 | mm | 0.0316 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.677 | mm | 0.0107 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 13.3988 | mm | 0.0536 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.1735 | mm | 0.0207 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
