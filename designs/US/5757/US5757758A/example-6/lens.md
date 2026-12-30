# Optical disc lens or collimator, 3 elements, 3.7663 mm

- lens: US5757758A/example-6
- source: US5757758A
- example: Example 6 in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7663
- magnification: -0.142857
- wavelength_um: 0.635
- reading: AI

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical pickup apparatus
objective lens and converging optical system for optical pickup and optical disk apparatus". It has
3 elements and 3 aspheric surfaces. The focal length is 3.7663 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635000 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22.7946 from surface 1.
- Stop: surface 3, the first face of the objective lens. The patent draws it there.
- Aperture: numerical aperture 0.60. It is printed for the disk side.
- Field: not given in the text.
- Image plane: surface 6, the rear face of the disk substrate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.531 | 1.7 | 1.49005 | element 1 |
| 2 | -13.265 | 5 | air | asphere |
| 3 | 2.062 | 2.6 | 1.49005 | element 2, asphere |
| 4 | -5.078 | 1.61 | air | asphere |
| 5 | infinity | 0.6 | 1.58 | element 3 |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 2 | -0.46139 | 2.3403E-03 | -3.9142E-03 | 2.0874E-03 | -2.4172E-04 | -4.541E-05 | 4.608E-06 |
| 3 | -0.83962 | 0 | 4.4559E-03 | 0 | 2.384E-04 | 6.6596E-06 | -7.7995E-06 |
| 4 | -17.696 | 0 | 9.968E-03 | 0 | -4.4437E-03 | 9.2652E-04 | -8.1284E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f12 | focal length of the collimator lens | surfaces 1 to 2 | 23.8 | mm | 0.05 | printed | Example 6 in text.md |
| f34 | focal length of the objective lens | surfaces 3 to 4 | 3.4 | mm | 0.01 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The substrate is 0.60 mm thick, as in the table. The patent also shows the lens with a substrate
  of 1.20 mm; it prints no other spaces for it.
- The distance of the light source is not printed. It follows from the printed magnification of
  -1/7; the image then lies within 0.006 mm of the rear face of the substrate, over the full
  numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
