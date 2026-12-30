# Autofocus sensor optics of a camera, magnification 0.60

- lens: US6847784B2/embodiment-2
- source: US6847784B2
- example: Numerical data 2, text.md
- type: relay lens for a focus sensor
- elements: 2
- surfaces: sphere, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- half_field_deg: not given
- magnification: -0.6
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

- Object at a distance of 3.32 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 11.33 | 2 | 1.58423 / 30.49 | condenser lens |
| 2 | sphere | -13.63 | 12.26 | air |  |
| 3 | sphere | infinity | 0.5 | 1.538 / 64 | infrared filter |
| 4 | sphere | infinity | 1.06 | air |  |
| 5 | coordinate break |  | 0 |  | to the middle of one of the two openings |
| 6 | sphere | infinity | 0.06 | air | stop |
| 7 | coordinate break |  | 0 |  | to the axis of the re-imaging lens |
| 8 | sphere | 2.91 | 3.5 | 1.58423 / 30.49 | re-imaging lens |
| 9 | sphere | infinity | 5.4 | air |  |
| 10 | coordinate break |  | 0 |  | back to the axis of the condenser lens |
| 11 | sphere | infinity | 0.7 | 1.516 / 64.1 | cover glass |
| 12 | sphere | infinity |  |  | image, the sensor |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0.599 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 0.063 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -0.662 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | lateral magnification: distance of the chief rays in the image plane over the distance of the object points | object points y = -0.5 and 0.5 | -0.6 |  | 0.017 | printed | Numerical data 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected: the text prints "r3 = =13.63"; it is -13.63, because |R1/R2| is printed as 0.83.
- Corrected: the shift of the opening is printed as 0.589; half the printed distance of the two
  openings, 1.198, is 0.599.
- Ray trace: the point on the axis meets the sensor at y = 0.936 mm, so the two pictures lie 1.87 mm
  apart. The magnification is -0.614, 2 percent off the printed one. The light is not sharp on the
  sensor, and LTL/fl is 0.78 where the patent prints 1.64. A radius of about 3.38 instead of 2.91
  for the re-imaging lens makes it sharp and gives LTL/fl 1.04, so 1.64 may be a misprint of 1.04.
  This is not certain, and the table is left as printed.
- The size of the openings is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
