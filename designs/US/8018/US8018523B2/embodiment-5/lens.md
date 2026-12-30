# Single plastic lens for a small camera, 1.10 mm F/3.2, embodiment 5

- lens: US8018523B2/embodiment-5
- source: US8018523B2
- example: Embodiment 5, table 5 in text.md
- type: camera, single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.1
- f_number: 3.2
- half_field_deg: 31.43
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
- Half field: 31.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.218726 | air | aperture stop |
| 2 | 0.85099 | 0.57 | 1.633 / 50.3 | plastic lens, asphere |
| 3 | -3.03379 | 0.299775 | air | asphere |
| 4 | infinity | 0.4 | 1.516 / 64.1 | cover glass |
| 5 | infinity | 0.261004 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1.032484 | 4.91165E-01 | 1.15285E+01 | -4.16617E+02 | 4.65358E+03 | -6.14256E+03 | -2.61503E+05 | 1.63099E+06 | -4.02552E+05 | -1.25879E+07 |
| 3 | -5135.702349 | -9.85649E-01 | 4.27563E+01 | -3.49721E+02 | 8.82636E+02 | 4.99674E+03 | -7.27329E+03 | -1.96229E+05 | 4.13844E+05 | 1.19862E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1 | mm | 0.02 | printed | table 5 |
| bf | paraxial image distance from the last surface |  | 0.261004 | mm | 0.007 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with nine tenths of the aperture, points on the axis and at 50, 80 and 100 % of
  the half field are blurred over 2.5, 2.3, 2.9, 4.3 micrometers rms, so all aspheric terms are
  right.
- The coefficients A to J of the patent belong to the 4th to 20th order.
- Misprint corrected: the index of the cover glass is printed "1.51.6" and taken as 1.516.
- The table prints 0.028051 behind the image plane; that is a shift of the best focus and is left
  out.
- The focal length printed is that for a distant object.
- The table calls the index nd, and the plots are for 546 nm. With the index at 546 nm that follows
  from the Abbe number (about 1.636 for the lens) the focal length and the printed last thickness
  come out within 0.001 mm; with 1.633 itself the focal length is 0.5 percent longer.
- The table was read by an AI from the text of the patent and traced before it was taken.
