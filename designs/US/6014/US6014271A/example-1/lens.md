# Optical pickup lens, 1 element, 2.928 mm

- lens: US6014271A/example-1
- source: US6014271A
- example: Example 1 in text.md
- type: optical pickup lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.928
- magnification: -0.2222
- wavelength_um: 0.78
- reading: AI

## Description

An optical pickup lens by Clarion Co., Ltd. from the patent "Objective lens for optical disc". It
has 1 element and 2 aspheric surfaces. The focal length is 2.928 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.145 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.1.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.54 | 2.43 | 1.51922 | element 1, asphere |
| 2 | -2.54979 | 1.848 | air | asphere |
| 3 | infinity | 1.2 | 1.55 | plate |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.08016 | -6.40957E-03 | -2.23361E-03 | 4.10737E-04 | -3.50889E-04 |
| 2 | -0.908246 | 1.16397E-02 | -4.98123E-03 | 5.01327E-05 | 4.83135E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.928 | mm | 0.0117 | printed | Example 1 in text.md |
| mag | magnification |  | -0.22222 |  | 0.003 | printed | M of Example 1 in text.md |
| image | image of the light source, distance from surface 2 through the cover plate to surface 4 |  | 3.048 | mm | 0.01 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the light source is not printed. It is the one that puts the image on the far side
  of the 1.2 mm cover plate (index 1.55) at the printed operating distance; the printed
  magnification then follows.
- The printed heights Z1 and Z2 of both surfaces (tables 4, 5, 8 and 9) follow from the terms to
  0.0001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
