# Night vision objective, 7 elements, f/1.2

- lens: US4266848A/objective-fig-3
- source: US4266848A
- example: objective of FIG. 3, in text.md
- type: objective
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 25
- wavelength_um: 0.5461
- reading: AI

## Description

The front lens of night vision glasses, by Rodenstock, with one aspheric surface in place of a
further lens. It images a field of 50 degrees onto the flat front face of an image amplifier and
bends straight lines on purpose. The scale is a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.82 | 16 | 1.81265 / 25.24 |  |
| 2 | 362.88 | 0.4 | air |  |
| 3 | 56.89 | 23.99 | 1.74795 / 44.49 |  |
| 4 | -144.99 | 2.8 | 1.92765 / 21.34 |  |
| 5 | 37.48 | 14 | air |  |
| 6 | infinity | 6 | air | stop |
| 7 | -49.89 | 2.8 | 1.70587 / 40.75 |  |
| 8 | -168.03 | 11.8 | 1.74795 / 44.49 |  |
| 9 | -50.89 | 7.2 | air |  |
| 10 | 72.15 | 16 | 1.79227 / 47.15 |  |
| 11 | 173.55 | 12 | air |  |
| 12 | 67.62 | 23.99 | 1.52458 / 59.22 | asphere |
| 13 | 86.67 | 16 | air |  |
| 14 | infinity | 0 | air | front face of the image amplifier, image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 12 | 1.032 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text.md, objective of FIG. 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the values for a focal length of 100. The real one is 25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
