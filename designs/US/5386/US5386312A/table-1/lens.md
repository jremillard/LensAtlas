# Collimating lens for a small display, 12.7 mm

- lens: US5386312A/table-1
- source: US5386312A
- example: Table
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.7
- wavelength_um: 0.6
- reading: AI

## Description

A lens that shows a small array of light-emitting diodes to the eye through a rotating mirror, in an
infrared viewer. It has five lenses, two of them cemented, and light passes it in parallel bundles
that meet at a stop outside the lens. From Hughes Aircraft.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the band 0.52 to 0.68 um; the patent does not name one wavelength.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.7 | air | stop |
| 2 | 22.6761 | 2.54 | 1.59 |  |
| 3 | -74.9521 | 0.127 | air |  |
| 4 | 12.1445 | 4.96095 | 1.59 |  |
| 5 | 284.9839 | 0.6780784 | air |  |
| 6 | -26.11806 | 2.442083 | 1.71 | flint glass |
| 7 | 8.17499 | 6.442964 | 1.511 |  |
| 8 | -12.78966 | 0.9874504 | air |  |
| 9 | 7.569962 | 2.54 | 1.59 |  |
| 10 | 13.6906 | 2.078355 | air |  |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.7 | mm | 0.13 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints inches. All lengths are multiplied by 25.4.
- The indexes are printed with three digits only (1.59, 1.71, 1.511). That is why the focal length
  comes out 0.9 % too long and the focus lies 0.07 mm behind the printed place of the display.
- The light runs from the display to the eye. Here it runs the other way, from the stop to the
  display.
- The table was read by an AI from the text of the patent and traced before it was taken.
