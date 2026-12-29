# Zoom lens, 6 elements, 36 to 77.6 mm, f/3.9 to 5.75

- lens: US5452134A/embodiment-3
- source: US5452134A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 3.9 to 5.75
- half_field_deg: 32.1 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 6
elements and one aspheric surface. The focal length is 36 to 77.6 mm at f/3.9 to 5.75, with a half
field of 32.1 to 15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 36 | 3.9 | 32.1 | 26.37479 | 46.70581 |
| 2 | not given | not given | not given | 13.1213 | 57.059804 |
| 3 | 77.6 | 5.75 | 15.45 | 0.99992 | 77.47198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.9095 | 1.6 | 1.772789 / 49.45 | element 1 |
| 2 | 18.6783 | 7.6 | air | asphere |
| 3 | 23.4846 | 2.5 | 1.860741 / 23.01 | element 2 |
| 4 | 30.8545 | d4 | air |  |
| 5 | 26.7679 | 3.25 | 1.58913 / 61.09 | element 3 |
| 6 | -89.6578 | 1.5 | air |  |
| 7 | 19.2836 | 5.2 | 1.5168 / 64.1 | element 4 |
| 8 | 155.2722 | 0.75 | air |  |
| 9 | -53.3715 | 3.4 | 1.7552 / 27.61 | element 5 |
| 10 | 17.9215 | 2.1 | air |  |
| 11 | -342.3326 | 2.45 | 1.68893 / 31.08 | element 6 |
| 12 | -26.3265 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.3649E-06 | 9.1917E-09 | -1.0967E-10 | 1.2836E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.70559 | mm | 0.187 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.47117 | mm | 0.31 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.5 in front of the fourth lens.
- The patent also prints spaces for a medium position without its focal length: d4 = 13.1213, back
  focus 57.05943. They give a focal length of 50.0 mm.
- The patent prints no focal length for position 2.
