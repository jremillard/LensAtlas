# Single plastic lens for a small camera, 1.26 mm F/3.2, embodiment 2

- lens: US8018523B2/embodiment-2
- source: US8018523B2
- example: Embodiment 2, table 2 in text.md
- type: camera, single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 3.2
- half_field_deg: 32.63
- wavelength_um: 0.546
- reading: AI

## Description

A camera lens made of one plastic element with the stop in front, by Samsung Techwin, from the
patent "Imaging optical system for image sensor". Such lenses serve small camera modules of phones;
both faces are strongly aspheric to flatten the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are for the d line (587.6 nm). The main wavelength is 546 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.195 | air | aperture stop |
| 2 | 1.00357 | 0.638952 | 1.633 / 50.3 | plastic lens, asphere |
| 3 | -3.11427 | 0.299792 | air | asphere |
| 4 | infinity | 0.299998 | air | plane without any glass |
| 5 | infinity | 0.355876 | air | plane without any glass |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.5329 | 1.07903E-01 | 2.96528E+01 | -6.7941E+02 | 6.29045E+03 | -2.85691E+03 | -3.2482E+05 | 1.45024E+06 | 1.78514E+06 | -1.2588E+07 |
| 3 | -2626.799076 | -1.94333E+00 | 4.74362E+01 | -3.66073E+02 | 9.04787E+02 | 3.48703E+03 | -6.82097E+03 | -1.27166E+05 | 4.93206E+05 | -3.91541E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.02 | printed | table 2 |
| bf | paraxial focus from the last surface of the table |  | 0.355876 | mm | 0.007 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with nine tenths of the aperture, points on the axis and at 50, 80 and 100 % of
  the half field are blurred over 1.9, 3.0, 5.8, 10.2 micrometers rms, so all aspheric terms are
  right.
- The coefficients A to J of the patent belong to the 4th to 20th order.
- The table calls the index nd, and the plots are for 546 nm. With the index at 546 nm that follows
  from the Abbe number (about 1.636 for the lens) the focal length and the printed last thickness
  come out within 0.001 mm; with 1.633 itself the focal length is 0.5 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
