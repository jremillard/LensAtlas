# Laser scanning lens, 3 elements, 300 mm, f/60

- lens: US4343531A/table-1
- source: US4343531A
- example: Lens of FIG. 9, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 19.48
- wavelength_um: 0.6328
- reading: AI

## Description

A lens for a laser scanner with a turning or swinging mirror, by Canon, made of three lenses. The
picture height is not proportional to the angle but follows f sin θ; electronics make up for the
uneven speed of the spot. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.6328 um
  (helium-neon) is assumed.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.48 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -84.0625 | 10.0373 | 1.73157 |  |
| 2 | 358.7871 | 8.6881 | air |  |
| 3 | -1846.3351 | 18.6742 | 1.6805 |  |
| 4 | -111.9705 | 15.1236 | air |  |
| 5 | 502.6931 | 20.5992 | 1.7031 |  |
| 6 | -187.8649 | 403.3103 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of Lens of FIG. 9, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
