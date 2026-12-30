# Telescope objective with a liquid lens element between two glasses, 44 in, f/8

- lens: US5345337A/table-iii
- source: US5345337A
- example: Table III in text.md
- type: telescope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44
- f_number: 8
- half_field_deg: 0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope objective by Lockheed Missiles &amp; Space Company, Inc. from the patent "Viscous
supercooled liquid lens elements having abnormal dispersion". It has 3 elements with spherical
surfaces only. The focal length is 44 mm at f/8, with a half field of 0.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.6554 | 0.5 | 1.6727 / 31.101 | element 1 |
| 2 | 8.4735 | 0.0411 | 1.64282 / 13.451 | element 2 |
| 3 | 9.1706 | 0.825 | 1.6516 / 58.403 | element 3 |
| 4 | 317.6253 | 43.0722 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44 | mm | 0.176 | printed | Table III in text.md |
| bf | paraxial focus from the last surface |  | 43.0722 | mm | 0.006 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is in inches; all lengths here are in inches.
- The middle element is a liquid (Cargille 642134) between the two glasses.
- The column "V_d" of the lens table holds other numbers; the Abbe numbers used here are those of
  the next table, calculated from the printed indices at five wavelengths.
- The last radius of the table, -20.8667, is that of the curved image surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
