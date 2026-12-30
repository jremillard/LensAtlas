# Zoom lens, 18 elements, 7.8 to 52.5 mm, f/3.63

- lens: US6025962A/embodiment-4
- source: US6025962A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 7.8 to 52.5
- f_number: 3.63
- half_field_deg: not given
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with an anti-vibration function". It has
18 elements and 2 aspheric surfaces. The focal length is 7.8 to 52.5 mm at f/3.63. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 19, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d14 | d19 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 7.8 | not given | 0.7 | 10.00001 | 1 | 9.27228 | 20.99985 |
| 2 | 52.5 | 3.63 | 19.99851 | 1.00001 | 14.09176 | 1.5 | 25.85951 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.8142 | 1 | 1.804581 / 25.5 | element 1 |
| 2 | 29.4552 | 10 | 1.593189 / 67.87 | element 2 |
| 3 | -534.6712 | 0.05 | air |  |
| 4 | 25.9415 | 6.5 | 1.772789 / 49.45 | element 3 |
| 5 | 65.6311 | d5 | air |  |
| 6 | 38.204 | 1.2 | 1.840421 / 43.35 | element 4, asphere |
| 7 | 7.3562 | 4 | air |  |
| 8 | -18.6604 | 0.6 | 1.796681 / 45.37 | element 5 |
| 9 | 31.5935 | 0.05 | air |  |
| 10 | 18.6012 | 2.3 | 1.740771 / 27.63 | element 6 |
| 11 | -15.0747 | 0.5 | air |  |
| 12 | -12.5393 | 0.6 | 1.796681 / 45.37 | element 7 |
| 13 | 39.551 | 1.25 | 1.860741 / 23.01 | element 8 |
| 14 | 464.2878 | d14 | air |  |
| 15 | 894.5325 | 3 | 1.61272 / 58.54 | element 9 |
| 16 | -11.1768 | 1 | 1.772789 / 49.45 | element 10 |
| 17 | -26.5149 | 0.054 | air |  |
| 18 | 40.4833 | 2 | 1.772789 / 49.45 | element 11 |
| 19 | -33.172 | d19 | air |  |
| 20 | -21.7501 | 1 | 1.713 / 53.93 | element 12 |
| 21 | 26.8789 | 1 | air |  |
| 22 | 18.6351 | 0.8 | 1.713 / 53.93 | element 13 |
| 23 | 10.7754 | 3.5 | 1.595071 / 35.51 | element 14 |
| 24 | 68.3527 | d24 | air |  |
| 25 | 31.2383 | 2.9472 | 1.713 / 53.93 | element 15 |
| 26 | -58.8526 | 0.1 | air |  |
| 27 | 238.5897 | 0.8 | 1.804581 / 25.5 | element 16 |
| 28 | 13.0508 | 4.0768 | 1.593189 / 67.87 | element 17 |
| 29 | 267.5593 | 0.1 | air |  |
| 30 | 21.52 | 3.8516 | 1.603001 / 65.42 | element 18 |
| 31 | -47.2216 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.8156E-05 | 1.287E-07 | -3.2011E-09 | 1.4163E-11 |
| 31 | 1 | 4.0254E-05 | -1.7463E-07 | 1.7729E-09 | -1.0187E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.99985 | mm | 0.084 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.85951 | mm | 0.103 | printed | lens table of Embodiment 4 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 42.294 | mm | 0.338 | printed | lens table of Embodiment 4 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 14 |  | -6.57 | mm | 0.0526 | printed | lens table of Embodiment 4 in text.md |
| f_g3 | focal length, third group, surfaces 15 to 19 |  | 17.416 | mm | 0.139 | printed | lens table of Embodiment 4 in text.md |
| f_g4 | focal length, fourth group, surfaces 20 to 24 |  | -24.7 | mm | 0.198 | printed | lens table of Embodiment 4 in text.md |
| f_g5 | focal length, fifth group, surfaces 25 to 31 |  | 18.165 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The kappa of the patent is 1 + K. The table above has K.
- The second asphere is called No. 32 in the patent. It is surface 31: the table is that of
  embodiment 2, where the aperture stop has a row of its own.
- Stop: not marked in this table. Embodiment 2 prints the same lens, with the stop 0.3 mm behind
  this surface.
