# Laser collimator of an optical pickup, one element, 23 mm, 650 nm

- lens: US6411587B1/example-8
- source: US6411587B1
- example: Table 14 in text.md
- type: laser collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23
- wavelength_um: 0.65
- reading: AI

## Description

A laser collimator by Konica Corporation from the patent "Optical pickup optical system, optical
pickup apparatus, coupling optical system, coupling optical system lens and recording/reproduction
apparatus". It has 1 element and 1 aspheric surface. The focal length is 23 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.89 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.7 | 1.5295 | olefin resin, grating not working at 650 nm, element 1 |
| 2 | -12.1785 | 0 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.953089 | -2.54425E-05 | -1.60249E-07 | 2.10488E-08 | -1.21174E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23 | mm | 0.092 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light source is 21.89 mm in front of the lens; the light leaves it parallel within 0.006 mrad.
- The front has a diffractive pattern in x and y that only works for the second light source, 780 nm
  and 0.1 mm beside the axis (first order, focal length 23.18 mm, distance 22.06 mm). At 650 nm the
  order is zero and the pattern does nothing, so it is left out here. Its terms are in table 14: C1
  y + C2 x² y + C3 y³.
- Example 7 has the same radii with a plain grating, example 9 the same front and a second
  diffractive pattern at the back.
- The table was read by an AI from the text of the patent and traced before it was taken.
