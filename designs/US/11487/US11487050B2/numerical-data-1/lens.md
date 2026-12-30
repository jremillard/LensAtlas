# Headset eyepiece, 2 elements, 44.99 mm, f/12.85

- lens: US11487050B2/numerical-data-1
- source: US11487050B2
- example: Numerical value data 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 44.99
- f_number: 12.85
- half_field_deg: 55 to 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
observation apparatus including same". It has 2 elements and three aspheric surfaces. The focal
length is 44.99 mm at f/12.85. It shows the picture of a small display to the eye. The stop is the
pupil of the eye, 3.5 mm wide, at two distances. One face is a Fresnel surface: flat as a whole,
with rings that have the slope of the profile given here. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d1 |
|---|---|---|---|---|
| 1 | 44.99 | 12.85 | 55 | 10 |
| 2 | 44.99 | 12.85 | 45 | 20 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 100000 | 3.5 | 1.5311 / 56 | element 1 |
| 3 | -80.546 | 0.7 | air | Fresnel surface, asphere |
| 4 | 237.548 | 15 | 1.5311 / 56 | element 2, asphere |
| 5 | -36.019 | 40.89 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.35561E-05 | 2.66207E-08 | -1.06533E-11 | 0 |
| 4 | 0 | -2.18599E-05 | 4.07744E-08 | -2.04247E-11 | 1.57785E-15 |
| 5 | 0 | 2.20301E-06 | -7.68945E-09 | 1.19113E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.99 | mm | 0.18 | printed | numerical value data 1 in text.md |
| f_2 | focal length | position 2 | 44.99 | mm | 0.18 | printed | numerical value data 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 151.54 | mm | 1.21 | printed | numerical value data 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 60.03 | mm | 0.48 | printed | numerical value data 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | position 1, 55 deg | 43 | mm | 0.43 | printed | numerical value data 1 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, 45 deg | 36.35 | mm | 0.36 | printed | numerical value data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays traced from the eye, with the Fresnel surface as a plane that bends the light like its
  profile: the chief ray at the edge of the field meets the display at 43.00 and 36.35 mm, printed
  are 43 and 36.35.
- The table was read by an AI from the text of the patent and traced before it was taken.
