# Laser scanning lens, 5 elements, 100 mm

- lens: US4400063A/embodiment-1
- source: US4400063A
- example: Embodiment of FIG. 2, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 22.5
- wavelength_um: 0.6328
- reading: AI

## Description

An f-theta lens for laser scanning, by Nippon Kogaku (Nikon), made of five lenses. The table runs
from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: 7.095 in front of surface 1.
- Entrance pupil diameter 6.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -152.993 | 1.5 | 1.51508 |  |
| 2 | -13.156 | 0.4 | air |  |
| 3 | -12.495 | 2.4 | 1.51508 |  |
| 4 | 120.666 | 2.4 | air |  |
| 5 | -33.261 | 1.8 | 1.51508 |  |
| 6 | -33.113 | 2.4 | air |  |
| 7 | -15.508 | 5.5 | 1.51508 |  |
| 8 | -18.472 | 2 | air |  |
| 9 | 283.413 | 4.5 | 1.51508 |  |
| 10 | -37.308 | 127.058 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of the embodiment, in text.md |
| f_g1 | focal length of surfaces 1 to 4 |  | -109.8 | mm | 0.9 | printed | data of the embodiment, in text.md |
| f_g3 | focal length of surfaces 7 and 8 |  | -508 | mm | 4.1 | printed | data of the embodiment, in text.md |
| f_g4 | focal length of surfaces 9 and 10 |  | 64 | mm | 0.5 | printed | data of the embodiment, in text.md |
| f_g2 | focal length of surfaces 5 and 6 |  | 2814 | mm | 60 | printed | data of the embodiment, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Radius of surface 4: the embodiment prints 120.666, the claim 120.668.
- Radius of surface 9: the patent prints 238.413, in the embodiment and in the claim. Two digits
  seem to be exchanged. With 283.413 the focal length is the printed 100 mm (96 mm with the printed
  number) and the last lens has 64.3 mm (printed 64.0, with the printed number 63.0).
- Check of the scan: at 7.5, 15 and 22.5 degrees the beam lands at 13.1, 26.2 and 39.3 mm; the focal
  length times the angle gives 13.1, 26.2 and 39.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
