# Single plastic lens for a phone camera, 2.5 mm, f/2.6

- lens: US6940649B2/singlet
- source: US6940649B2
- example: Single lens camera, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.6
- half_field_deg: 25
- wavelength_um: 0.55
- reading: AI

## Description

A camera lens of one plastic part for a small chip, by the University of Colorado. Alone it is sharp
only in the middle. With a wavy extra surface and a computer the picture gets sharp all over.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.077 | 1.7133 | 1.4934 | acrylic, asphere |
| 2 | -2.236 | 0.6498 | air | asphere |
| 3 | infinity | 1.1 | 1.5185 | BK7 |
| 4 | infinity | 0.55 | 1.5185 | BK7 |
| 5 | infinity | 0.1 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.299 | -3.75E-04 | -1.0932E-02 | -6.03E-03 |
| 2 | -3.14 | -1.049E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface |  | 0.1 | mm | 0.05 | printed | table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: 25 degrees is the largest half field angle of the plots.
- The patent adds a wavy cubic surface that blurs the picture evenly, and a computer sharpens it
  again. That extra surface is left out here; this is the lens without it.
- The table was read by an AI from the text of the patent and traced before it was taken.
