# Laser scanning lens, 2 elements, 463 mm, f/50

- lens: US4253724A/table-1-scanning-lens
- source: US4253724A
- example: TABLE 1, scanning lens, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 463
- f_number: 50
- half_field_deg: 30
- wavelength_um: 0.8
- reading: AI

## Description

The scanning lens of a laser printer, by Canon. A turning mirror in front of it sweeps the parallel
laser beam to both sides; the lens focuses it on the drum so that the spot moves evenly.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.8 | 12.42 | 1.50993 |  |
| 2 | 574.084 | 30.13 | air |  |
| 3 | 2174.316 | 15.07 | 1.78331 |  |
| 4 | -165.579 | 539.3314 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 463 | mm | 1.85 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the turning mirror is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
