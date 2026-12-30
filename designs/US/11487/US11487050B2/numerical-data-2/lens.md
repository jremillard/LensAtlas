# Headset eyepiece, 3 elements, 63.48 mm, f/18.14

- lens: US11487050B2/numerical-data-2
- source: US11487050B2
- example: Numerical value data 2, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 63.48
- f_number: 18.14
- half_field_deg: 60 to 47
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
observation apparatus including same". It has 3 elements and three aspheric surfaces. The focal
length is 63.48 mm at f/18.14. It shows the picture of a small display to the eye. The stop is the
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
| 1 | 63.48 | 18.14 | 60 | 10 |
| 2 | 63.48 | 18.14 | 47 | 20 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | infinity | 11.72 | 1.48749 / 70.4 | element 1, asphere |
| 3 | -39.013 | 0.5 | air | asphere |
| 4 | -104.408 | 3.2 | 1.634 / 23.9 | element 2 |
| 5 | -550.468 | 0.5 | air |  |
| 6 | -550 | 5 | 1.5311 / 56 | element 3 |
| 7 | -55.766 | 60.66 | air | Fresnel surface, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.89729E-06 | -8.84019E-10 | -1.25103E-12 | 1.57785E-15 |
| 3 | 0 | 8.01465E-06 | -1.13123E-08 | 6.33741E-12 | 0 |
| 7 | 0 | -1.82721E-06 | 2.989E-09 | -7.03142E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63.48 | mm | 0.254 | printed | numerical value data 2 in text.md |
| f_2 | focal length | position 2 | 63.48 | mm | 0.254 | printed | numerical value data 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 80 | mm | 0.64 | printed | numerical value data 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -203.79 | mm | 1.63 | printed | numerical value data 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 116.44 | mm | 0.932 | printed | numerical value data 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | position 1, 60 deg | 66.68 | mm | 0.67 | printed | numerical value data 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, 47 deg | 53.16 | mm | 0.53 | printed | numerical value data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays traced from the eye, with the Fresnel surface as a plane that bends the light like its
  profile: the chief ray at the edge of the field meets the display at 66.69 and 53.16 mm, printed
  are 66.68 and 53.16.
- The table was read by an AI from the text of the patent and traced before it was taken.
