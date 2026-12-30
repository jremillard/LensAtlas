# Camera lens of a single plastic element, 58.288 mm, f/15

- lens: US5365377A/table-2
- source: US5365377A
- example: Table II, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.288
- f_number: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji made of one plastic element for simple film cameras. It is hollow towards the
subject, and both surfaces are aspheric. The stop stands behind the lens, and the film is held
curved.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.63.
- Image: surface 4, sphere with the radius -125.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.4715 | 2.2 | 1.490231/57.5 | asphere |
| 2 | -8.7018 | 4.5 | air | asphere |
| 3 | infinity | 56.56 | air | stop |
| 4 | -125 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.5855173 | -1.2570972E-03 | 1.0223081E-05 | -2.8946884E-07 | 8.7560186E-10 |
| 2 | -5.3356303 | -1.5457518E-03 | 2.5768237E-05 | -1.3973854E-07 | -8.6070731E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.288 | mm | 0.233 | printed | Table II, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are one over the printed curvatures -0.0871726 and -0.114919.
- The conic constant is the printed K minus 1. The light on the axis then comes together within 0.1
  wavelengths; with K as printed it is three to six times worse.
- The distance of the film is printed from the lens; here it is split at the stop.
- The patent gives 125 mm as the radius of the film. It is taken as hollow towards the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
