# Phone camera lens with a ceramic front lens, 3 elements, 3.79 mm, f/2.88

- lens: US7751123B2/example-1
- source: US7751123B2
- example: Tables I and II, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.789
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for mobile phones by Schott, from a patent on optical elements made of clear ceramics. Its
front lens is clear yttrium oxide ceramic (index 1.9147), hard enough to serve as the cover glass as
well.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.34118 | 1 | 1.91470 / 36.2 | element 1 |
| 2 | 14.16802 | 0.59739 | air |  |
| 3 | infinity | 0.70797 | air | stop |
| 4 | -1.81781 | 1.21 | 1.53373 / 56.2 | element 2, asphere |
| 5 | -0.98389 | 0.099997 | air | asphere |
| 6 | 4.72134 | 0.78 | 1.58547 / 29.9 | element 3, asphere |
| 7 | 1.67633 | 1.865957 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0.737772 | -1.91167E-02 | -2.68967E-01 | 3.97731E-01 | -1.65926E-01 | 0 |
| 5 | -2.6406 | -2.20608E-01 | 1.33478E-01 | -8.24039E-02 | 2.21891E-02 | 3.63107E-04 |
| 6 | -165.444 | -6.04354E-02 | 3.15773E-02 | -6.80383E-03 | 4.63038E-04 | 2.47792E-05 |
| 7 | -10.7971 | -6.88965E-02 | 1.77122E-02 | -2.8172E-03 | 1.74517E-04 | 3.80665E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.789 | mm | 0.0152 | printed | lens table of Tables I and II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 7 is printed as "-688965E-02". It is read as -6.88965E-02. With it the lens is
  sharp.
- The patent gives the focal length and F-number for the lens before the front glass was replaced by
  ceramic.
- The table was read by an AI from the text of the patent and traced before it was taken.
