# Optical disc lens or collimator, 2 elements, 3.4 mm

- lens: US5757758A/example-5
- source: US5757758A
- example: Example 5 in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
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

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.08. The patent prints the
  numerical aperture on the disk side, 0.60, and no F-number.
- Field: not given in the text.
- Image plane: surface 4, the rear face of the disk substrate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.035 | 2.6 | 1.49005 | element 1, asphere |
| 2 | -5.334 | 1.59 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | element 2 |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 1 | -0.60508 | -2.4817E-03 | 5.0765E-03 | -1.5278E-03 | 2.2096E-04 | -1.7548E-05 | 1.2824E-05 |
| 2 | -22.558 | -1.4978E-03 | 1.235E-02 | -1.2153E-03 | -3.5254E-03 | 1.2143E-03 | -1.532E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The substrate is 0.60 mm thick, as in the table. The patent also shows the lens with a substrate
  of 1.20 mm; it prints no other spaces for it.
- Real rays over the full numerical aperture of 0.60 meet the axis within 0.005 mm of the rear face
  of the substrate.
- The table was read by an AI from the text of the patent and traced before it was taken.
