# Aspheric cylinder lens that couples a row of laser diodes into fibers, 1.06 µm

- lens: US5450244A/example
- source: US5450244A
- example: lens data in the text, text.md
- type: fiber coupling lens
- elements: 1
- surfaces: toroid, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.087
- f_number: 1.82
- half_field_deg: not given
- magnification: -3.03
- wavelength_um: 1.06
- reading: AI

## Description

A tiny cylinder lens that takes the fast, wide-open direction of light from laser diodes and focuses
it into optical fibers. Both faces are aspheric. The whole way from diode to fiber is half a
millimeter. In the other direction the lens has no power.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 1.06 µm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Cylinder lens: the first radius and the aspheric terms are in the YZ plane, with y in place of r.
  In the XZ plane both faces are straight.

## System

- Object at a distance of 0.071 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.64.
- Field: object heights up to 0.005.
- Image: surface 3, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 0.206, x: infinity | 0.098 | 1.83 | element 1, asphere |
| 2 | y: -0.087, x: infinity | 0.331 | air | to the fiber, asphere |
| 3 | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.7971 | -1.2003E+02 | 5.04869E+04 | -2.41203E+07 | 7.68848E+09 | -1.176771E+12 | 8.924943727E+13 | -3.058562317E+15 |
| 2 | -1.83326 | -1.38769E+02 | 1.05988E+04 | -7.64537E+05 | 2.06031E+08 | -1.205466504E+11 | 2.59151665E+13 | -1.55318264E+15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | in the YZ plane | 0.087 | mm | 0.0005 | printed | text |
| bf | image distance from the last surface | in the YZ plane, object distance as printed | 0.331 | mm | 0.003 | printed | text |
| magnification | magnification | in the YZ plane | -3.03 |  | 0.03 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is taken at the first face. The patent prints an aperture height of 0.059 and does not
  say in which plane.
- Printed: total length 0.500, which is 0.071 + 0.098 + 0.331.
- The table was read by an AI from the text of the patent and traced before it was taken.
