# Autofocus sensor optics of a camera, magnification 0.51

- lens: US6847784B2/embodiment-1
- source: US6847784B2
- example: Numerical data 1, text.md
- type: relay lens for a focus sensor
- elements: 2
- surfaces: sphere, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- half_field_deg: not given
- magnification: -0.51
- wavelength_um: 0.5876
- reading: AI

## Description

The optics by which an Olympus camera finds the focus. The picture of the camera lens falls on a
plane that corresponds to the film. A condenser lens and two small lenses side by side make two
pictures of it on a sensor; their distance tells how far the camera lens is out of focus. The file
describes one of the two halves; the other is its mirror image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- y points from the axis of the condenser lens to the opening of this half.

## System

- Object at a distance of 1.6 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.538 / 64 | infrared filter |
| 2 | sphere | infinity | 1.6 | air |  |
| 3 | sphere | 16.36 | 2 | 1.58423 / 30.49 | condenser lens |
| 4 | sphere | -16.36 | 16.84 | air |  |
| 5 | coordinate break |  | 0 |  | to the middle of one of the two openings |
| 6 | sphere | infinity | 0.06 | air | stop |
| 7 | coordinate break |  | 0 |  | to the axis of the re-imaging lens |
| 8 | sphere | 3.49 | 2.84 | 1.58423 / 30.49 | re-imaging lens |
| 9 | sphere | infinity | 5.57 | air |  |
| 10 | coordinate break |  | 0 |  | back to the axis of the condenser lens |
| 11 | sphere | infinity | 1.1 | 1.516 / 64.1 | cover glass |
| 12 | sphere | infinity |  |  | image, the sensor |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.697 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 0.04 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -0.737 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | lateral magnification: distance of the chief rays in the image plane over the distance of the object points | object points y = -0.5 and 0.5 | -0.51 |  | 0.027 | printed | Numerical data 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected: the text prints "d1 = 160"; the decimal point is lost. With 1.60 the light is sharp on
  the sensor.
- Ray trace: the point on the axis meets the sensor at y = 0.992 mm, so the two pictures lie 1.98 mm
  apart. The magnification is -0.488, 4 percent off the printed one; no reason was found.
- The size of the openings is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
