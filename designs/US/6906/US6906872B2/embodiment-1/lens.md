# Lens for a flat document scanner, 5 elements, 190 mm from page to sensor

- lens: US6906872B2/embodiment-1
- source: US6906872B2
- example: First embodiment, table 1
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

- Object at a distance of 155.15 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 4.
- Field: image heights up to 20.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.937 | 1.21 | 1.84 / 42.7 | element 1 |
| 2 | 13.95 | 0.29 | air |  |
| 3 | -698.309 | 0.7 | 1.76 / 26.5 | element 2 |
| 4 | 10.577 | 0.26 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 12.735 | 2.72 | 1.84 / 42.7 | element 3 |
| 7 | -23.227 | 0.29 | air |  |
| 8 | -11.244 | 5.19 | 1.84 / 28.6 | element 4 |
| 9 | -10.564 | 3.46 | air |  |
| 10 | -6.097 | 1.39 | 1.72 / 28.0 | element 5 |
| 11 | -12.943 | 16.41761 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| track | distance from the page to the sensor | with a glass window that the table leaves out | 190 | mm | 3 | printed | description |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the five lenses are 21.95, -13.60, 9.80, 205.94 and -15.78 mm; the
  table gives 20.1, -13.7, 10.1, 46.4 and -17.5 mm. The printed shape factors fit the radii. The
  table as a whole makes sense: the page of about 220 mm fills the sensor, the image comes at the
  right place and the light meets within 0.02 mm in the middle. So the printed focal lengths seem to
  belong to another version of the lens.
- The text gives a total length of 190 mm. The table and the calculated image distance add up to
  187.2 mm. The glass window in front of the sensor is not in the table.
- The stop has a printed diameter of 3.6 mm; seen from the front it looks 4.00 mm wide.
- The indexes are printed with two decimals only.
- Printed angle of the outermost light at the sensor: 39.53 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
