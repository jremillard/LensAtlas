# Near-infrared lens, 4 elements, 1.0588 mm, f/2.07

- lens: US9864168B2/embodiment-4
- source: US9864168B2
- example: Embodiment 4, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0588
- f_number: 2.07
- half_field_deg: 18.11
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 7 aspheric surfaces. The focal length is 1.0588 mm at
f/2.07, with a half field of 18.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.6175 / 23.35202 |  |
| 2 | -1.02391 | 0 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 0.604434 | 0.3 | 1.6175 / 23.35202 | asphere |
| 5 | 0.367997 | 0.195861 | air | asphere |
| 6 | -0.52892 | 0.3 | 1.6175 / 23.35202 | asphere |
| 7 | -0.76577 | 0.05 | air | asphere |
| 8 | 0.76423 | 0.5 | 1.6175 / 23.35202 | asphere |
| 9 | -1.40872 | 0.4 | air | asphere |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.19E+00 | -4.8E+00 | 1.36E+01 |
| 4 | 0 | 2.08E-01 | 0 | 0 |
| 5 | 0 | -3.58E+00 | 0 | 0 |
| 6 | 0 | 2.8E-02 | 0 | 0 |
| 7 | 0 | 3.64E-02 | 0 | 0 |
| 8 | 0 | -3.73E-01 | 3.84E-02 | 0 |
| 9 | 0 | 5.29E-01 | -4.75E-01 | 2.67E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0588 | mm | 0.01588 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.6175 in place of
  1.639753. With them the printed focal length is met within about 1 % and the image is sharp.
- The table does not list the stop. The text gives it a diameter of 0.498 mm and a thickness of 0.02
  mm, which is the space between lens 1 and lens 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
