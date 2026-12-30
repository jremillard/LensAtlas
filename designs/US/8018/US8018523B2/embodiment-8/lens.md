# Single plastic lens for a small camera, 1.14 mm F/3.2, embodiment 8

- lens: US8018523B2/embodiment-8
- source: US8018523B2
- example: Embodiment 8, table 8 in text.md
- type: camera, single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.14
- f_number: 3.2
- half_field_deg: 30.89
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

- Object at a distance of 270 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.293905 | air | aperture stop |
| 2 | 0.88548 | 0.57 | 1.633 / 50.3 | plastic lens, asphere |
| 3 | -3 | 0.299802 | air | asphere |
| 4 | infinity | 0.4 | 1.516 / 64.1 | cover glass |
| 5 | infinity | 0.296365 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.996648 | 9.27111E-02 | 1.71658E+01 | -4.45747E+02 | 4.78047E+03 | -6.08557E+03 | -2.64663E+05 | 1.60527E+06 | -5.05911E+05 | -1.07536E+07 |
| 3 | -3620.570929 | -1.26059E+00 | 4.22337E+01 | -3.48512E+02 | 8.89156E+02 | 4.89795E+03 | -5.91495E+03 | -1.82394E+05 | 4.3233E+05 | 3.02284E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.02 | printed | table 8 |
| bf | paraxial image distance from the last surface |  | 0.296365 | mm | 0.007 | printed | table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with nine tenths of the aperture, points on the axis and at 50, 80 and 100 % of
  the half field are blurred over 3.2, 2.8, 3.1, 13.1 micrometers rms, so all aspheric terms are
  right.
- The coefficients A to J of the patent belong to the 4th to 20th order.
- Misprint corrected: the index of the cover glass is printed "1.51.6" and taken as 1.516.
- The table prints 0.036783 behind the image plane; that is a shift of the best focus and is left
  out.
- The focal length printed is that for a distant object.
- The table calls the index nd, and the plots are for 546 nm. With the index at 546 nm that follows
  from the Abbe number (about 1.636 for the lens) the focal length and the printed last thickness
  come out within 0.001 mm; with 1.633 itself the focal length is 0.5 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
