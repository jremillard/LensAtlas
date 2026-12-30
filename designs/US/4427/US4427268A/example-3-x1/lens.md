# Angle finder, 9 elements, 15555 mm

- lens: US4427268A/example-3-x1
- source: US4427268A
- example: Example 3, x 1 in text.md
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
- Half field: 18 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.023 | 1 | 1.6968 / 55.5 | element 1 |
| 2 | 22.534 | 3.406 | air |  |
| 3 | -149.934 | 1.6 | 1.6968 / 55.5 | element 2 |
| 4 | -22.05 | 0.5 | air |  |
| 5 | 48 | 1.6 | 1.6968 / 55.5 | element 3 |
| 6 | -48 | 8.25 | air |  |
| 7 | -67.479 | 1 | 1.69895 / 30.1 | element 4 |
| 8 | 18 | 3 | 1.6968 / 55.5 | element 5 |
| 9 | -24.083 | 20.47 | air |  |
| 10 | 34.702 | 3 | 1.6968 / 55.5 | element 6 |
| 11 | 649.169 | 38.336 | air |  |
| 12 | infinity | 4 | 1.6968 / 55.5 | element 7 |
| 13 | -28.314 | 0.2 | air |  |
| 14 | 37.567 | 7 | 1.6968 / 55.5 | element 8 |
| 15 | -17.535 | 1.5 | 1.7552 / 27.5 | element 9 |
| 16 | -151.679 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ang | angular magnification |  | -1 | 1 | 0.06 | printed | heading of the example in text.md; the sign follows from the real image between the lens groups |
| fat | focal length of the attachment lens, surfaces 1 and 2 |  | -12.796 | mm | 0.01 | printed | last line of the example in text.md |
| fg1 | focal length of the first positive lens group, surfaces 3 to 6 |  | 18.086 | mm | 0.01 | printed | last line of the example in text.md |
| fg3 | focal length of the second positive lens group, surfaces 7 to 11 |  | 32.005 | mm | 0.01 | printed | last line of the example in text.md |
| fg4 | focal length of the eyepiece, surfaces 12 to 16 |  | 22.603 | mm | 0.01 | printed | last line of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This finder is put behind the eyepiece of a single lens reflex camera, so that one can look from
  above. The light enters and leaves parallel.
- The angular magnification by the table is -1.004. The minus sign means that this lens turns the
  image over; the mirror or prism of the real finder is not in the table.
- The attachment lens is in front of the first positive lens group. For the higher magnification it
  is replaced by another one behind that group.
- The table was read by an AI from the text of the patent and traced before it was taken.
