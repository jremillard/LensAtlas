# Eyepiece, 2 elements, 21 mm, f/4.2

- lens: US5689373A/example-2
- source: US5689373A
- example: Example 2 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: 4.2
- half_field_deg: 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens". It has 2 elements and 2
aspheric surfaces. The focal length is 21 mm at f/4.2, with a half field of 11.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 18.5 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.002 | 3.7 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -8.299 | 1.5 | air | asphere |
| 3 | infinity | 31 | 1.52542 / 55.78 | element 2 |
| 4 | -8.786 | 0.2235749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.0015 | -3.0154E-04 | -6.7635E-06 | -1.8613E-07 |
| 2 | 0.0914 | 4.6486E-05 | -3.0691E-06 | -6.0497E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the field of view to the eye. Here the order is turned around:
  the light comes from the eye. The patent sets the eyepiece to -0.5 diopter, which moves the focus
  by 0.22 mm: that is the calculated image distance here, since the field of view lies on the last
  surface (d0 = 0). The F-number belongs to a beam of 5 mm and is not from the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
