# Document scanner lens, 5 elements, 44.766 mm, f/4.49

- lens: US7027236B2/embodiment-4
- source: US7027236B2
- example: Embodiment 4, tables 10 and 11 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.766
- f_number: 4.49
- half_field_deg: 18.8
- magnification: -0.11102
- wavelength_um: 0.5461
- reading: AI

## Description

A document scanner lens by Ricoh Company, Ltd. from the patent "Original reading lens, original
reading lens unit, original reading device, and image forming device". It has 5 elements and 1
aspheric surface. The focal length is 44.766 mm at f/4.49, with a half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), column ne; the printed focal length belongs to it.
  The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 423.856 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.435 | 3.562 | 1.71615 / 53.94 | element 1 |
| 2 | 40.316 | 0.1 | air |  |
| 3 | 14.853 | 5.141 | 1.72793 / 37.99 | element 2 |
| 4 | -112.443 | 1.5 | 1.67764 / 32.17 | element 3 |
| 5 | 7.634 | 4.605 | air |  |
| 6 | infinity | 3.024 | air | stop |
| 7 | -21.272 | 1.129 | 1.69417 / 31.08 | element 4, asphere |
| 8 | -56.656 | 1.736 | air |  |
| 9 | -100.039 | 6.817 | 1.48914 / 70.44 | element 5 |
| 10 | -10.319 | 37.62138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 9.66508 | 1.21655E-05 | 1.98194E-07 | 1.254E-08 | 6.51065E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.766 | mm | 0.179 | printed | Embodiment 4, tables 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the contact glass (3.2 mm) on which the original lies and the cover glass
  (1 mm) of the sensor, but not their distances from the lens. They are left out here.
- The object distance is calculated from the printed magnification. The lens images an original up
  to 152.4 mm from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
