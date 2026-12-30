# Lens that prints the date on film in a camera, 5.13 mm, 1 to 1

- lens: US6507710B1/example-1
- source: US6507710B1
- example: Example 1 in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.13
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

- Object at a distance of 9.07 from surface 1.
- Stop: 1.44 in front of surface 1.
- Aperture: 1 mm diameter at the stop.
- Field: not given in the text.
- Image plane: at the paraxial focus of the table, compared below with the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.2 | 1.46 | 1.492 / 57.5 | plastic |
| 2 | -2.608 | 10.46903 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.24744E-02 | -7.29504E-03 | 3.57048E-03 | -5.76013E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.13 | mm | 0.0205 | printed | text before the table in text.md |
| bf | paraxial image distance |  | 10.47 | mm | 0.0419 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 0, the object, is a small liquid crystal display (long side 3.0 mm, its center 2.00 mm
  beside the axis). The image is about the same size.
- The table was read by an AI from the text of the patent and traced before it was taken.
