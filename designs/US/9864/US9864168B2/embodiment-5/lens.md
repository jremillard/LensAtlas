# Near-infrared lens, 4 elements, 3.614 mm, f/2.3

- lens: US9864168B2/embodiment-5
- source: US9864168B2
- example: Embodiment 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.614
- f_number: 2.3
- half_field_deg: 4.896
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 7 aspheric surfaces. The focal length is 3.614 mm at f/2.3,
with a half field of 4.896 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100000000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.896 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3176 | air | stop |
| 2 | 1.052815 | 0.52 | 1.6175 / 23.35202 | asphere |
| 3 | -50.0992 | 0.04 | air |  |
| 4 | 0.89579 | 0.32 | 1.6175 / 23.35202 | asphere |
| 5 | 0.513552 | 0.801427 | air | asphere |
| 6 | -1.19688 | 0.28 | 1.6175 / 23.35202 | asphere |
| 7 | 0.445971 | 0.184473 | air | asphere |
| 8 | 1.020037 | 0.4 | 1.6175 / 23.35202 | asphere |
| 9 | -0.62529 | 0.1 | air | asphere |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.009547 | -3.09E-02 | -1.23E-01 | 1.2E-01 | -1.35E-01 |
| 4 | -0.38324 | 0 | 0 | 0 | 0 |
| 5 | -0.17923 | 0 | 0 | 0 | 0 |
| 6 | 3.536838 | 0 | 0 | 0 | 0 |
| 7 | 0 | 7.22E-01 | 0 | 0 | 0 |
| 8 | 0 | -1.04E+00 | 0 | 0 | 0 |
| 9 | 0 | 4.08E-01 | -1.76E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.614 | mm | 0.05421 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.6175 in place of
  1.639753. With them the printed focal length is met within about 1 % and the image is sharp.
- The text gives 2.678 mm from the first surface to the image, the table adds up to 2.646 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
