# Microscope condenser for low magnifications, 43.6 mm

- lens: US6643061B2/example-4-low
- source: US6643061B2
- example: Example 4 of structure, low magnification
- type: microscope condenser
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The lens under the stage of a microscope that lights the specimen from below, by Olympus. For weak
objectives of 1.25 to 4 times the two upper parts of the condenser are swapped for one weak lens;
the lower part stays.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10.4 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.02 | 8.77 | 1.48749 / 70.2 | element 1 |
| 2 | -17.26 | 3.16 | 1.58921 / 41.1 | element 2 |
| 3 | -59.01 | 11.33 | air |  |
| 4 | infinity | 6.9 | 1.51633 / 64.1 | element 3 |
| 5 | -30 | 36.79802 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | in air | 43.63 | mm | 0.1 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed last distance reaches the stage, 3.64 mm below the lens. In parallel light the lens
  forms its image 36.80 mm behind it in air: that is far above the stage, so the light is still wide
  where it meets the specimen and fills a large field.
- The patent moves two half-moon shields near the pupil of this lens. They cut the light on one
  side, so that clear specimens become visible at low magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
