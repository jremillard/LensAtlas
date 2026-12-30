# Lens for a flat document scanner, 5 elements, 190 mm from page to sensor

- lens: US6906872B2/embodiment-2
- source: US6906872B2
- example: Second embodiment, table 2
- type: scanner lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a flatbed scanner: it makes a small picture of a page on a line sensor of 40.8 mm. The
company wanted a short way from the page to the sensor, so that the scanner can be thin. The light
leaves toward the edge of the sensor at a steep angle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 130.58 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 3.95.
- Field: image heights up to 20.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.16 | 5.05 | 1.74 / 27.2 | element 1 |
| 2 | 11.558 | 16.7 | air |  |
| 3 | 7.252 | 3.89 | 1.64 / 59.0 | element 2 |
| 4 | 13.458 | 0.64 | air |  |
| 5 | infinity | 0.14 | air | stop |
| 6 | 24.409 | 3.37 | 1.71 / 54.0 | element 3 |
| 7 | -61.952 | 0.36 | air |  |
| 8 | -13.154 | 2.1 | 1.55 / 62.3 | element 4 |
| 9 | -7.015 | 0.81 | air |  |
| 10 | -4.689 | 3.96 | 1.85 / 23.8 | element 5 |
| 11 | -10.177 | 20.10802 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| track | distance from the page to the sensor | with a glass window that the table leaves out | 190 | mm | 3 | printed | description |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the five lenses are -42.43, 24.68, 24.56, 27.16 and -10.18 mm; the
  table gives -63.7, 19.7, 25.1, 24.4 and -15.3 mm. The printed shape factors fit the radii. The
  table as a whole makes sense: the page of about 220 mm fills the sensor, the image comes at the
  right place and the light meets within 0.02 mm in the middle. So the printed focal lengths seem to
  belong to another version of the lens.
- The text gives a total length of 190 mm. The table and the calculated image distance add up to
  187.7 mm. The glass window in front of the sensor is not in the table.
- The stop has a printed diameter of 3.62 mm; seen from the front it looks 3.95 mm wide.
- The indexes are printed with two decimals only.
- Printed angle of the outermost light at the sensor: 35.55 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
