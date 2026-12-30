# Fly-eye lens element for a stepper illuminator, 2 elements, f/2, 365 nm

- lens: US5760963A/test-example-2
- source: US5760963A
- example: Second test example, table 3, in text.md
- type: illumination, fly-eye lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- wavelength_um: 0.365
- reading: AI

## Description

One small lens of a fly-eye lens, by Nikon. In a stepper, hundreds of such lenses side by side cut
the light of a mercury lamp into pieces and lay the pieces on top of each other on the mask, so that
the mask is evenly lit. Here each small lens is made of two parts, so that it obeys the sine
condition: then every point of the mask also gets light of the same cone. The table is scaled to a
focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 365 nm (quartz).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the paraxial focus, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.63129 | 0.3 | 1.474552 | element 1 |
| 2 | -2.00792 | 0.67612 | air |  |
| 3 | 2.00792 | 0.3 | 1.474552 | element 2 |
| 4 | -0.63129 | 0 | air |  |

Materials are the refractive index. The patent names quartz and prints its index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Second test example, table 3, text.md: standardized to 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the focus is calculated; the patent does not print it. The light comes together
  close to the last surface, as usual for fly-eye lenses.
- The patent prints the offense against the sine condition for five apertures (table 4). It is not
  compared here.
- The table was read by an AI from the text of the patent and traced before it was taken.
