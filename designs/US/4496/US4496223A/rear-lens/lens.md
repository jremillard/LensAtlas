# Single-element camera lens, 103 mm f/12

- lens: US4496223A/rear-lens
- source: US4496223A
- example: Rear lens, table I and the text before it
- type: photographic lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.05
- f_number: 12
- half_field_deg: 28.69
- wavelength_um: 0.5876
- reading: AI

## Description

The single plastic lens of an instant camera, by Polaroid. The back is an asphere that lessens
distortion. The stop and the shutter lie behind the lens. The other examples of the patent put a
front part before it for a longer focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1784.83 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/12 for drawings.
- Half field: 28.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.796 | 3.155 | 1.4917 / 57.2 | acrylic |
| 2 | 28.227 | 103.6758 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.72E-06 | 1.3E-08 | -7.29E-10 | 6.39E-12 | -2.13E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.05 | mm | 0.2 | printed | description |
| bf | back focal distance | object at 17.32 focal lengths | 103.68 | mm | 0.3 | printed | description |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies behind the lens; the distance is not printed.
- Table I and the text give the same lens, once for a focal length of 1 and once in mm. The text has
  more digits and is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
