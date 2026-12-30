# Optical disc lens, 2 elements, 1.7644 mm, f/0.588

- lens: US6741406B2/embodiment-1
- source: US6741406B2
- example: Table 1 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7644
- f_number: 0.588
- wavelength_um: 0.41
- reading: AI

## Description

An optical disc lens by Sharp Kabushiki Kaisha from the patent "Objective lens, optical
pickup-device equipped with same and assembling method of same". It has 2 elements and 3 aspheric
surfaces. The focal length is 1.7644 mm at f/0.588.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at about 410 nm, calculated from the printed index and Abbe number at the d
  line (1.58913 / 61.3 and 1.5168 / 64.2).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: numerical aperture 0.85. The beam in front of the lens is 3 mm wide.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.67214 | 1.8 | 1.6056 / 61.3 | element 1, asphere |
| 2 | 13.5296 | 0.096 | air | asphere |
| 3 | 1.45892 | 1.278616 | 1.6056 / 61.3 | element 2, asphere |
| 4 | infinity | 0.13 | air |  |
| 5 | infinity | 0.1 | 1.5302 / 64.2 | cover of the disc |
| 6 | infinity | -0.004021955 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.547154 | 3.52965E-03 | -2.97628E-05 | 8.17575E-04 | -6.72788E-04 | 1.82666E-04 | -2.57842E-05 | -3.68467E-06 |
| 2 | 53.376623 | 1.35569E-02 | -9.81308E-03 | -8.64608E-04 | 9.11478E-04 | 3.66842E-04 | -2.61076E-04 | -3.65166E-05 |
| 3 | 0.166987 | -1.4044E-02 | -2.41664E-02 | 9.04842E-03 | -3.12037E-02 | 4.17409E-02 | -1.36725E-02 | -7.56099E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7644 | mm | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the stop as a plane at a distance of 0 in front of surface 1.
- The table prints the space between the two lenses as 0.96. The text says 0.096. Only 0.096 gives
  the printed focal length and a sharp spot. It is corrected here.
- One term of surface 1 is printed as "-0.25.7842E-04". It is read as -0.257842E-04.
- The patent puts the image on the back of the cover, 0.1 mm thick. The paraxial focus of the table
  lies 0.004 mm in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
