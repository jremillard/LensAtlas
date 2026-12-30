# Lens that prints the date on film in a camera, 5.186 mm, 1 to 1

- lens: US6507710B1/example-5
- source: US6507710B1
- example: Example 5 in text.md
- type: projection lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.1859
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

- Object at a distance of 9.28 from surface 1.
- Stop: 0.65 in front of surface 1.
- Aperture: 1.13 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.379 | 0.95 | 1.492 / 57.5 | plastic |
| 2 | -2.029 | 10.874 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.46014E-02 | -8.80057E-02 | 8.48541E-02 | -2.85857E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.16 | mm | 0.03 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 0, the object, is a small liquid crystal display (long side 3.0 mm, its center 2.00 mm
  beside the axis). The image is about the same size.
- The printed focal length (5.16 mm) is 0.5 percent shorter than that of the table (5.186 mm) and
  the printed image distance (10.77 mm) 0.9 percent shorter. The patent prints both radii twice, so
  they are kept, and the image distance is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
