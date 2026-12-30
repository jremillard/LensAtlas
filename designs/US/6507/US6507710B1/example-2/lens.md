# Lens that prints the date on film in a camera, 5.02 mm, 1 to 1

- lens: US6507710B1/example-2
- source: US6507710B1
- example: Example 2 in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.02
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic lens by Fuji Photo Film for a one-time-use camera. It projects a tiny display with
the date onto the film, about 1 to 1. The front face is spherical, the rear face aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index and the Abbe number are those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7.94 from surface 1.
- Stop: 0.47 in front of surface 1.
- Aperture: 0.99 mm diameter at the stop.
- Field: not given in the text.
- Image plane: at the paraxial focus of the table, compared below with the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.909 | 3 | 1.492 / 57.5 | plastic |
| 2 | -2.669 | 10.05904 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.25885E-02 | -7.36008E-03 | 3.64898E-03 | -6.04595E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | text before the table in text.md |
| bf | paraxial image distance |  | 10.06 | mm | 0.0402 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 0, the object, is a small liquid crystal display (long side 3.0 mm, its center 2.00 mm
  beside the axis). The image is about the same size.
- Aperture: the patent text prints a stop diameter of 1.99 mm. With F/8 and about 5 mm focal length,
  as in examples 1 and 3 (1.0 mm), it is taken as 0.99 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
