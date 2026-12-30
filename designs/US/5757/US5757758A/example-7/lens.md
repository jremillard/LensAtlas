# Optical disc lens or collimator, 3 elements, 4.0507 mm

- lens: US5757758A/example-7
- source: US5757758A
- example: Example 7 in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.0507
- magnification: -0.142857
- wavelength_um: 0.635
- reading: AI

## Description

An optical disc lens or collimator by Konica Corporation from the patent "Optical pickup apparatus
objective lens and converging optical system for optical pickup and optical disk apparatus". It has
3 elements and 4 aspheric surfaces. The focal length is 4.0507 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635000 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 24.4445 from surface 1.
- Stop: surface 3, the first face of the objective lens. The patent draws it there.
- Aperture: numerical aperture 0.60. It is printed for the disk side.
- Field: not given in the text.
- Image plane: surface 6, the rear face of the disk substrate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.437 | 2 | 1.49005 | element 1, asphere |
| 2 | -12.283 | 5 | air | asphere |
| 3 | 1.949 | 2.6 | 1.49005 | element 2, asphere |
| 4 | -6.451 | 1.24 | air | asphere |
| 5 | infinity | 0.6 | 1.58 | element 3 |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 1 | -4.5063 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.80094 | 0 | 3.45E-05 | 0 | 0 | 0 | 0 |
| 3 | -0.75 | -2.5458E-03 | 9.5788E-03 | -9.2962E-04 | -3.4608E-04 | 3.447E-04 | -2.2401E-05 |
| 4 | -22.576 | 9.1968E-04 | 2.2135E-02 | -5.1943E-03 | -3.7996E-03 | 1.2559E-03 | -2.2579E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f12 | focal length of the coupling lens | surfaces 1 to 2 | 16 | mm | 0.1 | printed | Example 7 in text.md |
| f34 | focal length of the objective lens | surfaces 3 to 4 | 3.4 | mm | 0.01 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The substrate is 0.60 mm thick, as in the table. The patent also shows the lens with a substrate
  of 1.20 mm; it prints no other spaces for it.
- The distance of the light source is not printed. It follows from the printed magnification of
  -1/7; the image then lies within 0.006 mm of the rear face of the substrate, over the full
  numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
