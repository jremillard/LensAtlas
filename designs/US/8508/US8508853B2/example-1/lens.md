# Projection lens, 5 elements, 1 mm, f/2.2

- lens: US8508853B2/example-1
- source: US8508853B2
- example: Example 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/2.2, with a
half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.096 | 0.21 | 1.491 / 57.6 | asphere |
| 2 | 0.672 | 1.067 | air | asphere |
| 3 | infinity | 0.693 | air | stop |
| 4 | -4.172 | 0.341 | 1.491 / 57.6 | asphere |
| 5 | -0.982 | 0.714 | air | asphere |
| 6 | 6.259 | 0.358 | 1.5891 / 61.1 |  |
| 7 | -1.891 | 0.312 | air |  |
| 8 | 30.698 | 0.071 | 1.8052 / 25.4 |  |
| 9 | 1.101 | 0.441 | 1.5891 / 61.1 |  |
| 10 | -5.106 | 0.545 | air |  |
| 11 | infinity | 1.367 | 1.5163 / 64.1 | plane plate |
| 12 | infinity | -0.0001994656 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.84871 | 1.1694E-02 | 1.08573E+00 | -1.85568E+00 | 1.4103E+00 | 4.44298E-02 | -6.5406E-01 | -2.95484E+00 | 1.88193E+00 | 1.71706E+00 | 1.20443E+01 | 1.37788E+01 | -6.00719E+01 | 1.41939E+00 | 3.59416E+01 |
| 2 | -0.96228 | 3.7105E-02 | 1.62831E+00 | -1.18829E+00 | -1.55294E+00 | 8.85037E+00 | 3.70587E+00 | -7.86069E+00 | -4.44743E+01 | -1.13249E+02 | -1.52762E+02 | 5.10882E+02 | 2.49042E+03 | 4.13159E+03 | -1.58966E+04 |
| 4 | 0 | 0 | 1.16671E-01 | -1.22219E+00 | 3.15742E+00 | -1.44243E+00 | -6.67673E+00 | 1.22751E+01 | -5.42113E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 1.31549E-01 | -1.97403E-02 | -7.80627E-01 | 2.35438E+00 | 6.92801E-01 | -7.69505E+00 | 7.38562E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
