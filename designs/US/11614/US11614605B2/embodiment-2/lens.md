# Infrared lens with four plastic lenses, 4 elements, 3.61 mm, f/1.4

- lens: US11614605B2/embodiment-2
- source: US11614605B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.61
- f_number: 1.4
- half_field_deg: 37.06
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens with four plastic lenses from the patent "Four-piece infrared single wavelength
lens system" by NEWMAX TECHNOLOGY CO., LTD.. It has 4 lens elements. It works with one color of
invisible light and is fast, as needed for cameras that measure distance or recognize faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength in the infrared, see the notes. The printed index
  and Abbe number at the d line (587.6 nm) are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1100 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.794 | 0.515 | 1.6199 | plastic, printed 1.64/22.46, asphere |
| 2 | 2.187 | 0.343 | air | asphere |
| 3 | infinity | 0.039 | air | stop |
| 4 | 2.19 | 0.512 | 1.6199 | plastic, printed 1.64/22.46, asphere |
| 5 | 3.542 | 0.973 | air | asphere |
| 6 | -2.538 | 0.35 | 1.6199 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.608 | 0.038 | air | asphere |
| 8 | 1.785 | 0.536 | 1.6199 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.273 | 0.965 | air | asphere |
| 10 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.2 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.92875 | -6.3721E-03 | 7.6307E-03 | 1.3404E-03 | -2.069E-03 | 8.5302E-05 | 8.8449E-05 | 4.7436E-05 |
| 2 | -0.31648 | -3.5334E-02 | -1.1912E-02 | 1.0021E-02 | -2.783E-03 | -5.8866E-04 | -9.2964E-05 | 2.4694E-04 |
| 4 | -1.2265 | -2.4142E-02 | -1.2338E-02 | -5.2146E-03 | -4.1831E-03 | 1.6874E-03 | 4.2839E-04 | 2.8263E-04 |
| 5 | 2.8518 | -8.9309E-03 | -1.5229E-02 | -1.9173E-02 | 7.0247E-03 | -1.4204E-03 | 5.3459E-04 | 1.9863E-04 |
| 6 | -41.253 | -2.6597E-02 | 4.1108E-02 | -7.1291E-02 | 5.0861E-02 | -2.0662E-02 | 3.6663E-03 | -4.5144E-04 |
| 7 | -1.1086 | 8.9199E-02 | -6.0473E-02 | 2.7145E-02 | -7.1344E-03 | 1.6846E-03 | -4.9462E-04 | 1.0708E-04 |
| 8 | -11.109 | -5.1612E-02 | -6.1204E-03 | 6.346E-03 | 4.9868E-04 | -7.4596E-04 | 1.4271E-04 | -8.7651E-06 |
| 9 | -6.1104 | -2.6298E-02 | -1.3365E-02 | 9.397E-03 | -2.7589E-03 | 4.1756E-04 | -3.0267E-05 | 7.0273E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | Table 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the patent prints the index and Abbe number at the d line, but its focal lengths hold for
  infrared light. With the d line indices the focal length would be 0.5 to 4 % off. The indices here
  are calculated from the printed focal lengths of the single lenses; within each patent they agree
  to about 0.002 for the same material. With them focal length and image distance fit.
- Wavelength: not printed. 0.85 um is an estimate from the calculated indices. The filter is taken
  as 1.510 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
