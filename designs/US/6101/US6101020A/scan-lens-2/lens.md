# Laser scanning lens, 2 elements, 210 mm

- lens: US6101020A/scan-lens-2
- source: US6101020A
- example: Embodiment 2, table 4 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 209.91
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji, of one negative and one positive lens of the same
glass. It stands behind the turning mirror and works together with a collimator lens whose zone
plate cancels the change of focus with the color of the laser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Field: not given in the text.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12.24 | air | stop, turning mirror |
| 2 | sphere | -240.05 | 11.33 | 1.71222 |  |
| 3 | sphere | infinity | 18 | air |  |
| 4 | sphere | infinity | 23.33 | 1.71222 |  |
| 5 | sphere | -102.58 | 233.73 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 209.91 | mm | 0.01 | printed | F_2 in table 5 |
| image_distance | paraxial distance of the image from surface 5 |  | 233.73 | mm | 0.02 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror. The light goes straight on here, without the fold, and the
  scan angle is the field angle.
- The indices at 760 and 800 nm are 1.71334 and 1.71118.
- The collimator of this embodiment is in collimator-2.
- The table was read by an AI from the text of the patent and traced before it was taken.
