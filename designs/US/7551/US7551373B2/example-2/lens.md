# Small wide-angle lens, 4 elements, 1 mm

- lens: US7551373B2/example-2
- source: US7551373B2
- example: Example 2, tables 3 to 5, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 80.5
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens with a very large field of view by Konica Minolta Opto from the patent "Image pickup
optical system", for example for cameras in cars. It has 4 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 80.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.64395 | 0.51884 | 1.72916 / 54.67 | element 1 |
| 2 | 2.39118 | 1.60459 | air |  |
| 3 | -4.56561 | 0.51884 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 4.04117 | 0.89532 | air | asphere |
| 5 | -10.76378 | 0.92015 | 1.7859 / 43.93 | element 3 |
| 6 | -1.72484 | 0.43796 | air |  |
| 7 | infinity | 0.94098 | air | stop |
| 8 | -4.88805 | 0.97305 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.19585 | 0.74917 | air | asphere |
| 10 | infinity | 0.79123 | 1.546 / 59.20 | filter plate |
| 11 | infinity | 0.19456 | 1.5255 / 58.60 | cover glass |
| 12 | infinity | 0.5381661 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.5839176E-01 | -2.9458494E-02 | 1.2399661E-02 | -4.5136915E-03 |
| 4 | 0 | 8.5044469E-02 | 7.590092E-01 | -9.9410758E-01 | 8.2857573E-01 |
| 8 | 0 | -1.8103517E-01 | 1.886528E-02 | 2.0580995E-01 | -2.8019987E-01 |
| 9 | 0 | 1.0839222E-01 | -2.2289569E-01 | 2.6052088E-01 | -8.2524062E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table of Example 2, tables 3 to 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 mm. It is calculated: 1 mm. The printed ratios f/f2 =
  -0.25 and f2/f4 = -1.44 follow from the table (-0.253 and -1.448).
- The table was read by an AI from the text of the patent and traced before it was taken.
