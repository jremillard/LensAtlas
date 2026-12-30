# Projection lens with variable focal length, 7 elements, 1 mm, f/2.42

- lens: US8199419B2/example-4
- source: US8199419B2
- example: Example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.42
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable
focusing lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal
length is 1 mm at f/2.42, with a half field of 29.2 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.42 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 | d17 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.42 | 29.2 | 1.726 | 0.133 | 0.076 | 0.001582239 | 125.54 |
| 2 | not given | not given | not given | 1.246 | 0.319 | 0.37 | 0.00171567 | 125.54 |
| 3 | 1 | not given | not given | 1.726 | 0.119 | 0.09 | 0.001555462 | 597.79 |
| 4 | not given | not given | not given | 1.246 | 0.3 | 0.389 | 0.001467123 | 597.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.726 | 0.096 | 1.497 / 81.5 | asphere |
| 2 | 1.04 | d2 | air | asphere |
| 3 | 3.34 | 0.225 | 1.804 / 46.6 |  |
| 4 | -5.937 | 0.807 | air |  |
| 5 | infinity | 0.954 | air | mask, stop |
| 6 | 63.755 | 0.126 | 1.7725 / 49.6 |  |
| 7 | -2.139 | d7 | air |  |
| 8 | -1.079 | 0.06 | 1.8467 / 23.8 |  |
| 9 | 8.849 | 0.064 | air |  |
| 10 | -1.613 | 0.329 | 1.804 / 46.6 |  |
| 11 | -1.276 | 0.268 | air |  |
| 12 | -33.242 | 0.251 | 1.497 / 81.5 |  |
| 13 | -1.535 | d13 | air |  |
| 14 | 2.434 | 0.229 | 1.7292 / 54.7 |  |
| 15 | -14.462 | 0.764 | air |  |
| 16 | infinity | 1.327 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.1975E-02 | 1.7138E-01 | -1.2254E-01 | -2.6551E-01 | 7.6985E-02 | 5.8373E-01 | -6.3763E-01 | 2.0206E-01 |
| 2 | 0 | 5.5966E-02 | 1.1941E-01 | -2.8023E-01 | 1.348E-01 | -2.8184E-01 | 5.7547E-02 | 3.6861E-01 | -3.1856E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
