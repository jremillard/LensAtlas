# Near-infrared lens, 3 elements, 2.5616 mm, f/2.22

- lens: US9864168B2/embodiment-1
- source: US9864168B2
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.5616
- f_number: 2.22
- half_field_deg: 36.1
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 3 elements with 6 aspheric surfaces. The focal length is 2.5616 mm at
f/2.22, with a half field of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12727 | air | stop |
| 2 | 1.151139 | 0.51 | 1.5262 / 55.63452 | asphere |
| 3 | -167.34 | 0.296489 | air | asphere |
| 4 | -1.11041 | 0.532417 | 1.5262 / 55.63452 | asphere |
| 5 | -1.21872 | 0.510314 | air | asphere |
| 6 | 1.230499 | 0.361281 | 1.5262 / 55.63452 | asphere |
| 7 | 0.764089 | 0.36 | air | asphere |
| 8 | infinity | 0.21 | 1.5115 / 64.2 | plane plate |
| 9 | infinity | 0.385 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.7839721E-02 | 4.4054737E-02 | -7.62442363E-01 | 1.398532503E+00 | -9.682710644E+00 | 3.571081656E+01 | -5.582129617E+01 |
| 3 | 0 | -1.80210174E-01 | -7.55286781E-01 | 1.110817088E+00 | -1.677479594E+00 | -1.557681967E+00 | 0 | 0 |
| 4 | 0 | -1.70304259E-01 | -1.774214489E+00 | 1.065840905E+01 | -2.370906044E+01 | 2.670690794E+01 | -1.6200458E+01 | 0 |
| 5 | 1.097413 | -1.23411613E-01 | 1.169170197E+00 | -2.025499469E+00 | 5.905125575E+00 | -6.30895851E+00 | 3.199135509E+00 | 0 |
| 6 | -0.65339 | -1.112804329E+00 | 1.164130931E+00 | -7.89364157E-01 | 2.59769069E-01 | 6.464826E-03 | -1.6099134E-02 | 0 |
| 7 | -3.58075 | -5.34342342E-01 | 6.35678424E-01 | -5.3439723E-01 | 2.75980253E-01 | -8.0064437E-02 | 9.235139E-03 | 2.89327E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5616 | mm | 0.03842 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.5262 in place of 1.535,
  1.5115 in place of 1.52. With them the printed focal length is met within about 1 % and the image
  is sharp.
- The rays meet about 0.08 mm in front of the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
