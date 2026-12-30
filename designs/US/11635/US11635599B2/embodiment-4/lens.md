# Infrared projection lens, 3 elements, 4.47 mm, f/2.87

- lens: US11635599B2/embodiment-4
- source: US11635599B2
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.47
- f_number: 2.87
- half_field_deg: 5.75
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
4.47 mm at f/2.87, with a half field of 5.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.43 | air |  |
| 2 | infinity | -0.43 | air | stop |
| 3 | 0.903 | 0.721 | 1.62 / 22.5 | asphere |
| 4 | 2.08 | 0.773 | air | asphere |
| 5 | 1.678 | 0.213 | 1.62 / 22.5 | asphere |
| 6 | 0.362 | 0.564 | air | asphere |
| 7 | -1.687 | 0.539 | 1.62 / 22.5 | asphere |
| 8 | -0.649 | 0.5 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.52977 | -1.254E-02 | 6.4475E-01 | -8.268E-01 | -5.5242E+00 | 2.716E+01 | -4.3519E+01 | 2.5245E+01 |
| 4 | -102.02 | 1.0022E+00 | -2.1057E+00 | -5.0806E+00 | 3.9904E+01 | 6.3879E+01 | -6.5037E+02 | 9.9155E+02 |
| 5 | -84.639 | -1.801E+00 | 2.7348E+00 | -1.1584E+00 | -5.9562E+02 | 5.2315E+03 | 1.3012E+04 | -1.9567E+05 |
| 6 | -0.73369 | -3.6147E+00 | 2.7387E+01 | -4.135E+01 | 1.0244E+03 | -2.3871E+04 | 2.5328E+05 | -1.163E+06 |
| 7 | 4.1572 | 4.1679E-02 | -1.5716E+00 | -3.3595E+01 | 4.3705E+02 | -1.9645E+03 | 4.3101E+03 | -3.8E+03 |
| 8 | -0.67031 | -1.4911E-01 | -1.1446E-01 | -9.4871E+00 | 4.1914E+01 | -3.9742E+01 | -1.5142E+02 | 2.8699E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0223 | printed | Table 7 and 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.64). The printed focal lengths of the single elements do
  not fit these: over all embodiments they give 1.6200 for 1.64. The indices fit plastics at about
  0.94 um. The lens is written with these calculated indices; with them the printed focal length and
  image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
