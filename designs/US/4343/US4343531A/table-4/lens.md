# Laser scanning lens, 3 elements

- lens: US4343531A/table-4
- source: US4343531A
- example: Lens of FIG. 15, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.6328
- reading: AI

## Description

A lens for a laser scanner with a turning or swinging mirror, by Canon, made of three lenses. The
picture height is not proportional to the angle but follows f (tan θ - 3/8 tan³ θ); electronics make
up for the uneven speed of the spot. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser, which the patent does not print; 0.6328 um
  (helium-neon) is assumed.

## System

- Object at infinity.
- Stop: 40 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.4559 | 9.5336 | 1.70948 |  |
| 2 | 391.6876 | 7.3424 | air |  |
| 3 | 3831.1843 | 14.1276 | 1.79148 |  |
| 4 | -111.6434 | 1.0016 | air |  |
| 5 | 1032.638 | 17.8627 | 1.6735 |  |
| 6 | -169.3872 | 372.6994 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | data of the first lens (FIG. 9), in text.md; this one has the same scale |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print the focal length. It is 299.99 mm, calculated from the table; the first
  lens of the patent has 300 mm, and all four belong to the same scanner.
- The table was read by an AI from the text of the patent and traced before it was taken.
