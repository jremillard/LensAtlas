# Angle finder, 9 elements, -10188 mm

- lens: US4427268A/example-1-x2
- source: US4427268A
- example: Example 1, x 2 in text.md
- type: angle finder
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An angle finder by Canon Kabushiki Kaisha from the patent "Variable magnification ratio lens". It has
9 elements with spherical surfaces only. It is afocal: parallel light leaves it parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. It is the pupil of the eye behind the last surface.
- Entrance pupil diameter: 5.
- Half field: 9 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.8 | 1.60311 / 60.7 | element 1 |
| 2 | -19.894 | 0.4 | air |  |
| 3 | 40.435 | 1.8 | 1.60311 / 60.7 | element 2 |
| 4 | -40.435 | 3.43 | air |  |
| 5 | -13.181 | 1 | 1.72 / 50.2 | element 3 |
| 6 | 27.69 | 2.57 | air |  |
| 7 | -67.479 | 1 | 1.69895 / 30.1 | element 4 |
| 8 | 24.095 | 3 | 1.6968 / 55.5 | element 5 |
| 9 | -24.095 | 20.47 | air |  |
| 10 | 34.702 | 3 | 1.6968 / 55.5 | element 6 |
| 11 | 649.17 | 40.29 | air |  |
| 12 | 275.635 | 4 | 1.6968 / 55.5 | element 7 |
| 13 | -31.194 | 0.2 | air |  |
| 14 | 22.996 | 7 | 1.6968 / 55.5 | element 8 |
| 15 | -22.996 | 1.5 | 1.7552 / 27.5 | element 9 |
| 16 | 63.585 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ang | angular magnification |  | -2 | 1 | 0.06 | printed | heading of the example in text.md; the sign follows from the real image between the lens groups |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This finder is put behind the eyepiece of a single lens reflex camera, so that one can look from
  above. The light enters and leaves parallel.
- The angular magnification by the table is -1.947. The minus sign means that this lens turns the
  image over; the mirror or prism of the real finder is not in the table.
- The attachment lens is behind the first positive lens group. For the lower magnification it is
  replaced by another one in front of that group.
- The table was read by an AI from the text of the patent and traced before it was taken.
