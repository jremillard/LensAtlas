# Camera lens for visible and infrared light, 6 elements, 3.494 mm, f/1.8

- lens: US10746973B2/embodiment-4
- source: US10746973B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.494
- f_number: 1.8
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for visible and infrared light from the patent "Optical image capturing system having
six lenses, visible light image plane, and infrared light image plane" by ABILITY OPTO-ELECTRONICS
TECHNOLOGY CO. LTD.. It has 6 lens elements. A very wide lens for day and night cameras. A plate in
front of the image blocks infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.83874974 | 2 | 1.702/41.15 | glass, asphere |
| 2 | 5.093998161 | 4.604 | air | asphere |
| 3 | -62.47132045 | 9.008 | 2.002/19.32 | glass, asphere |
| 4 | -51.49724991 | 0.2 | air | asphere |
| 5 | infinity | 0.525 | air | stop |
| 6 | -8.49338434 | 3.782 | 1.497/81.56 | glass, asphere |
| 7 | -4.219891859 | 0.2 | air | asphere |
| 8 | 14.73946027 | 4.956 | 1.497/81.56 | glass, asphere |
| 9 | -6.43052881 | 0.2 | air | asphere |
| 10 | -80.76094682 | 4.449 | 1.497/81.56 | glass, asphere |
| 11 | -6.067266679 | 0.101 | air | asphere |
| 12 | -6.432499639 | 2 | 2.002/19.32 | glass, asphere |
| 13 | -161.8418547 | 0.975 | air | asphere |
| 14 | infinity | 1.2 | 1.517/64.13 | plane-parallel plate |
| 15 | infinity | 0.8 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.631296E-04 | -1.544068E-07 | 0 |
| 2 | 0 | -5.562694E-04 | -9.346227E-10 | -3.849725E-17 |
| 3 | 0 | -4.17167E-04 | 1.821172E-05 | -4.532436E-07 |
| 4 | 0 | 1.620696E-03 | -1.242134E-05 | 1.397579E-05 |
| 6 | 0 | 1.021772E-03 | -1.492844E-04 | 1.119642E-05 |
| 7 | 0 | 5.79822E-04 | 2.459098E-05 | 5.600989E-07 |
| 8 | 0 | -1.141554E-03 | 2.801288E-05 | -2.012977E-07 |
| 9 | 0 | 7.890995E-04 | -1.653208E-05 | 7.993127E-07 |
| 10 | 0 | 1.764937E-03 | -2.579581E-05 | -3.217421E-07 |
| 11 | 0 | 5.240971E-04 | -2.63067E-05 | 2.372252E-06 |
| 12 | 0 | -1.59447E-03 | 1.114888E-04 | -3.65426E-07 |
| 13 | 0 | -5.248986E-04 | 8.623637E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.494 | mm | 0.014 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 80 deg | 5 | mm | 0.1 | printed | data of Embodiment 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The same lens is also meant for infrared light of 850 nm. The image plane for it is not given in
  the lens table.
- The patent prints the index without a wavelength; 1.517/64.13 and 1.497/81.56 are the values at
  the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
