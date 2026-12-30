# Optical disc lens or collimator, 2 elements, 3.4 mm

- lens: US5757758A/example-8
- source: US5757758A
- example: Example 8 in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- magnification: -0.142857
- wavelength_um: 0.635
- reading: AI

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical pickup apparatus
objective lens and converging optical system for optical pickup and optical disk apparatus". It has
2 elements and 2 aspheric surfaces. The focal length is 3.4 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635000 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 26.723 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.60. It is printed for the disk side.
- Field: not given in the text.
- Image plane: surface 4, the rear face of the disk substrate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.418 | 2.6 | 1.58701 | element 1, asphere |
| 2 | -6.882 | 2.15 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | element 2 |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 1 | -0.507215 | -1.42759E-03 | 5.34297E-04 | -3.89938E-07 | -3.79877E-04 | -9.17427E-06 | 9.75781E-06 |
| 2 | -22.8834 | -1.31434E-03 | 7.66401E-03 | 4.68086E-05 | -2.64211E-03 | 7.87643E-04 | -6.88801E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The substrate is 0.60 mm thick, as in the table. The patent also shows the lens with a substrate
  of 1.20 mm; it prints no other spaces for it.
- The distance of the light source is not printed. It follows from the printed magnification of
  -1/7; the image then lies within 0.006 mm of the rear face of the substrate, over the full
  numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
