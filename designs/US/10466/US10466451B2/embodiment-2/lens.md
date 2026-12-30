# Infrared projection lens, 2 elements, 3.41 mm, f/2.5

- lens: US10466451B2/embodiment-2
- source: US10466451B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.41
- f_number: 2.5
- half_field_deg: 7.35
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Two-piece infrared single
wavelength projection lens system". It has 2 elements with 4 aspheric surfaces. The focal length is
3.41 mm at f/2.5, with a half field of 7.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 0.998 | 0.66 | 1.6112 / 24 | asphere |
| 3 | 2.144 | 0.109 | air | asphere |
| 4 | infinity | 1.108 | air | stop |
| 5 | -0.69 | 1.094 | 1.6112 / 24 | asphere |
| 6 | -0.722 | 0.52 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.80206 | 1.0798E-01 | -2.2946E-02 | 3.105E-01 | -1.5676E-01 | -4.0402E-01 | 7.1086E-01 |
| 3 | 10.268 | -3.6078E-02 | -9.5929E-02 | -8.2733E-02 | 7.9209E-02 | -7.5366E-01 | -6.6697E+00 |
| 5 | -0.56615 | -8.8284E-01 | -4.9527E+00 | 3.3172E+01 | -2.7957E+02 | 8.9296E+02 | -8.178E+02 |
| 6 | -0.72445 | 3.7508E-02 | -4.295E-01 | 1.3693E+00 | -2.6424E+00 | 2.0075E+00 | -9.9271E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0171 | printed | Table 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6112 for 1.636. Glass of 1.694 / 53.2 has this
  index near 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
