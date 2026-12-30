# Optical pickup lens, 1 element, 2.8 mm

- lens: US6014271A/example-2
- source: US6014271A
- example: Example 2 in text.md
- type: optical pickup lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.8
- magnification: -0.2
- wavelength_um: 0.78
- reading: AI

## Description

An optical pickup lens by Clarion Co., Ltd. from the patent "Objective lens for optical disc". It
has 1 element and 2 aspheric surfaces. The focal length is 2.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.007 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.09.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.43 | 2.1 | 1.51922 | element 1, asphere |
| 2 | -2.55008 | 1.759 | air | asphere |
| 3 | infinity | 1.2 | 1.55 | plate |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.22971 | -6.77E-03 | -3.74787E-03 | 1.20019E-03 | -8.91418E-04 |
| 2 | -0.895677 | 8.98595E-03 | -4.63726E-03 | -9.84744E-04 | 2.35854E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.0112 | printed | Example 2 in text.md |
| mag | magnification |  | -0.2 |  | 0.003 | printed | M of Example 2 in text.md |
| image | image of the light source, distance from surface 2 through the cover plate to surface 4 |  | 2.959 | mm | 0.01 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the light source is not printed. It is the one that puts the image on the far side
  of the 1.2 mm cover plate (index 1.55) at the printed operating distance; the printed
  magnification then follows.
- The printed heights Z1 and Z2 of both surfaces (tables 4, 5, 8 and 9) follow from the terms to
  0.0001 mm.
- Misprint corrected: A3 of the second surface (here A8) is printed as +0.984744E-03 and taken as
  -0.984744E-03. Only then do the printed heights Z2 of table 9 follow, for example -0.4641 at 1.5
  mm; as printed it is -0.4137.
- The magnification is printed as "-115.0", for -1/5.0; the text below the table says 0.20.
- The table was read by an AI from the text of the patent and traced before it was taken.
